package lab;

import java.net.*;
import java.net.http.*;
import java.nio.file.*;
import java.security.*;
import java.util.*;
import java.util.concurrent.*;
import javax.net.ssl.*;
import org.springframework.boot.*;
import org.springframework.boot.autoconfigure.*;
import org.springframework.context.annotation.Bean;
import org.springframework.http.*;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.core.authority.SimpleGrantedAuthority;
import org.springframework.security.oauth2.server.resource.authentication.*;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.web.bind.annotation.*;

@SpringBootApplication
@RestController
public class App {
  public static void main(String[] args) {
    if (System.getenv("TLS_PASSWORD") != null)
      System.setProperty("javax.net.ssl.trustStorePassword", System.getenv("TLS_PASSWORD"));
    SpringApplication.run(App.class, args);
  }

  static String env(String k, String v) {
    return System.getenv().getOrDefault(k, v);
  }

  @Bean
  SecurityFilterChain security(HttpSecurity h) throws Exception {
    h.authorizeHttpRequests(
        r ->
            r.requestMatchers("/actuator/health/**", "/actuator/prometheus")
                .permitAll()
                .requestMatchers("/api/admin/**")
                .hasRole("admin")
                .requestMatchers(HttpMethod.DELETE, "/api/products/*")
                .hasRole("admin")
                .requestMatchers(HttpMethod.POST, "/api/products")
                .hasAnyRole("admin", "developer", "service-writer")
                .requestMatchers(HttpMethod.PUT, "/api/products/*")
                .hasAnyRole("admin", "developer", "service-writer")
                .requestMatchers("/api/inventory")
                .hasAnyRole("user", "developer", "admin")
                .requestMatchers("/api/**")
                .hasAnyRole("viewer", "user", "developer", "admin", "service-reader")
                .anyRequest()
                .denyAll());
    var converter = new JwtAuthenticationConverter();
    converter.setJwtGrantedAuthoritiesConverter(
        j ->
            Optional.ofNullable(j.getClaimAsStringList("roles")).orElse(List.of()).stream()
                .<org.springframework.security.core.GrantedAuthority>map(
                    s -> new SimpleGrantedAuthority("ROLE_" + s))
                .toList());
    return h.csrf(c -> c.disable())
        .sessionManagement(
            s ->
                s.sessionCreationPolicy(
                    org.springframework.security.config.http.SessionCreationPolicy.STATELESS))
        .oauth2ResourceServer(o -> o.jwt(j -> j.jwtAuthenticationConverter(converter)))
        .build();
  }

  record Item(int id, String name, java.math.BigDecimal price, int quantity) {}

  final Map<Integer, Item> items = new ConcurrentHashMap<>();

  public App() {
    items.put(1, new Item(1, "Milk", new java.math.BigDecimal("3.49"), 20));
    items.put(2, new Item(2, "Bread", new java.math.BigDecimal("2.25"), 50));
    items.put(3, new Item(3, "Eggs", new java.math.BigDecimal("4.99"), 30));
  }

  @GetMapping({"/api/hello", "/api/profile", "/api/security/identity", "/api/admin/status"})
  Object who(Principal p) {
    return Map.of("subject", p.getName(), "status", "up");
  }

  @GetMapping({"/api/products", "/api/prices", "/api/inventory"})
  Object list() {
    return items.values();
  }

  @GetMapping("/api/products/{id}")
  Object get(@PathVariable int id) {
    return Optional.ofNullable(items.get(id))
        .orElseThrow(
            () -> new org.springframework.web.server.ResponseStatusException(HttpStatus.NOT_FOUND));
  }

  @PostMapping("/api/products")
  Item add(@RequestBody Item x) {
    if (items.putIfAbsent(x.id(), x) != null)
      throw new org.springframework.web.server.ResponseStatusException(HttpStatus.CONFLICT);
    return x;
  }

  @PutMapping("/api/products/{id}")
  Item update(@PathVariable int id, @RequestBody Item x) {
    if (id != x.id())
      throw new org.springframework.web.server.ResponseStatusException(HttpStatus.BAD_REQUEST);
    items.put(id, x);
    return x;
  }

  @DeleteMapping("/api/products/{id}")
  void remove(@PathVariable int id) {
    items.remove(id);
  }
}
