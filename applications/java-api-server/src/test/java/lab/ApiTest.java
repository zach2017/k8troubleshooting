package lab;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

import org.junit.jupiter.api.Test;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.security.test.context.support.WithMockUser;
import org.springframework.test.web.servlet.MockMvc;

@SpringBootTest(
    properties = {
      "ISSUER=https://issuer.invalid",
      "spring.security.oauth2.resourceserver.jwt.jwk-set-uri=https://issuer.invalid/keys"
    })
@AutoConfigureMockMvc
class ApiTest {
  @org.springframework.beans.factory.annotation.Autowired MockMvc mvc;

  @Test
  void anonymous() throws Exception {
    mvc.perform(get("/api/products")).andExpect(status().isUnauthorized());
  }

  @Test
  @WithMockUser(roles = "viewer")
  void viewer() throws Exception {
    mvc.perform(get("/api/products")).andExpect(status().isOk());
    mvc.perform(delete("/api/products/1")).andExpect(status().isForbidden());
  }

  @Test
  @WithMockUser(roles = "admin")
  void admin() throws Exception {
    mvc.perform(get("/api/admin/status")).andExpect(status().isOk());
  }
}
