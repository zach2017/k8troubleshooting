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
import org.springframework.util.LinkedMultiValueMap;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestClient;

@org.springframework.scheduling.annotation.EnableScheduling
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
                .denyAll());
    return h.build();
  }

  @Bean
  ApplicationRunner call() {
    return args -> {
      fetch();
    };
  }

  private String token;
  private long renewAt;

  @org.springframework.scheduling.annotation.Scheduled(initialDelay = 60000, fixedDelay = 60000)
  synchronized void fetch() {
    var http =
        RestClient.builder()
            .requestFactory(
                new org.springframework.http.client.JdkClientHttpRequestFactory(
                    HttpClient.newBuilder()
                        .connectTimeout(java.time.Duration.ofSeconds(8))
                        .build()))
            .build();
    if (System.currentTimeMillis() >= renewAt) {
      var form = new LinkedMultiValueMap<String, String>();
      form.add("grant_type", "client_credentials");
      var response =
          http.post()
              .uri(System.getenv("ISSUER") + "/protocol/openid-connect/token")
              .headers(h -> h.setBasicAuth("java-service-client", System.getenv("CLIENT_SECRET")))
              .contentType(MediaType.APPLICATION_FORM_URLENCODED)
              .body(form)
              .retrieve()
              .body(Map.class);
      token = (String) response.get("access_token");
      renewAt =
          System.currentTimeMillis()
              + 1000L * (((Number) response.get("expires_in")).longValue() - 20);
    }
    System.out.println(
        "Products "
            + http.get()
                .uri(env("API", "http://java-api-server:8080/api/products"))
                .headers(h -> h.setBearerAuth(token))
                .retrieve()
                .body(String.class));
  }
}
