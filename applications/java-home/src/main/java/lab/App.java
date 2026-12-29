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

  @GetMapping(value = "/", produces = "text/html")
  String home() {
    return """
    <!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Market Lab</title><style>body{background:#f4f7ff;color:#001d6c;font:18px system-ui;margin:12% auto;padding:24px;max-width:740px}h1{font-size:clamp(32px,7vw,70px);letter-spacing:-.05em;margin:20px 0}a,button{display:inline-block;background:#0f62fe;color:white;padding:16px;margin:6px 0;text-decoration:none;border:0;font:inherit}.night{background:#101b35;color:white}</style>
    <header>MARKET LAB &nbsp; / &nbsp; Kubernetes + SSO</header><h1>Grocery operations</h1><p>Sign in to check prices or manage store access. Open both tools to try single sign-on.</p>
    <a href="https://app.demo.local:8443/">View products →</a> <a href="https://admin.demo.local:8443/">Administration →</a>
    <button onclick="document.body.classList.toggle('night')">Light / dark</button></html>
    """;
  }
}
