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
      var pass = System.getenv("TLS_PASSWORD").toCharArray();
      String dir = env("TLS_DIR", "/tls") + "/";
      var km = KeyManagerFactory.getInstance(KeyManagerFactory.getDefaultAlgorithm());
      km.init(KeyStore.getInstance(new java.io.File(dir + "client.p12"), pass), pass);
      var tm = TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm());
      tm.init(KeyStore.getInstance(new java.io.File(dir + "trust.p12"), pass));
      var ssl = SSLContext.getInstance("TLS");
      ssl.init(km.getKeyManagers(), tm.getTrustManagers(), null);
      var result =
          HttpClient.newBuilder()
              .sslContext(ssl)
              .build()
              .send(
                  java.net.http.HttpRequest.newBuilder(
                          URI.create(env("API", "https://java-mtls-server:8443/")))
                      .timeout(java.time.Duration.ofSeconds(10))
                      .build(),
                  HttpResponse.BodyHandlers.ofString());
      if (result.statusCode() != 200) throw new IllegalStateException("mTLS failed");
      System.out.println("Peer accepted " + result.body());
    };
  }
}
