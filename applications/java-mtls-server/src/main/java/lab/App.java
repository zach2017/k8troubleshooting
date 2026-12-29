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
                .anyRequest()
                .permitAll());
    return h.build();
  }

  @GetMapping("/")
  String peer(jakarta.servlet.http.HttpServletRequest req) {
    var cert =
        ((java.security.cert.X509Certificate[])
                req.getAttribute("jakarta.servlet.request.X509Certificate"))
            [0];
    if (!cert.getSubjectX500Principal().getName().equals("CN=java-mtls-client"))
      throw new org.springframework.web.server.ResponseStatusException(HttpStatus.FORBIDDEN);
    return cert.getSubjectX500Principal().getName();
  }
}
