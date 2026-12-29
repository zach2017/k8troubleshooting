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
import org.springframework.web.client.RestClient;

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
                .authenticated());
    var resolver =
        new org.springframework.security.oauth2.client.web
            .DefaultOAuth2AuthorizationRequestResolver(regs, "/oauth2/authorization");
    resolver.setAuthorizationRequestCustomizer(
        org.springframework.security.oauth2.client.web.OAuth2AuthorizationRequestCustomizers
            .withPkce());
    var logout =
        new org.springframework.security.oauth2.client.oidc.web.logout
            .OidcClientInitiatedLogoutSuccessHandler(regs);
    logout.setPostLogoutRedirectUri("{baseUrl}/");
    h.oauth2Login(o -> o.authorizationEndpoint(e -> e.authorizationRequestResolver(resolver)))
        .logout(l -> l.logoutSuccessHandler(logout));
    return h.build();
  }

  @org.springframework.beans.factory.annotation.Autowired
  org.springframework.security.oauth2.client.registration.ClientRegistrationRepository regs;

  @GetMapping(value = "/", produces = "text/html")
  String profile(
      @org.springframework.security.core.annotation.AuthenticationPrincipal
          org.springframework.security.oauth2.core.oidc.user.OidcUser u) {
    var roles = u.getClaimAsStringList("roles");

    return "<title>Market lab</title><body style='font:18px"
               + " system-ui;margin:10%;color:#002d9c'><h1>java-web-client</h1><p>"
        + org.springframework.web.util.HtmlUtils.htmlEscape(
            u.getPreferredUsername() + " · " + roles + " · " + u.getClaimAsStringList("groups"))
        + "</p><a href=/products>View products</a> <a href=/logout>Sign"
        + " out</a><script>setTimeout(()=>alert('Session may expire in two"
        + " minutes'),780000)</script>";
  }

  @GetMapping("/products")
  Object products(
      @org.springframework.security.oauth2.client.annotation.RegisteredOAuth2AuthorizedClient("kc")
          org.springframework.security.oauth2.client.OAuth2AuthorizedClient c) {
    return RestClient.create()
        .get()
        .uri(env("API", "http://java-api-server:8080/api/products"))
        .headers(h -> h.setBearerAuth(c.getAccessToken().getTokenValue()))
        .retrieve()
        .body(Object.class);
  }
}
