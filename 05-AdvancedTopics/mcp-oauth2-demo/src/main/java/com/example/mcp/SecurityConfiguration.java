package com.example.mcp;

import com.nimbusds.jose.jwk.JWKSet;
import com.nimbusds.jose.jwk.RSAKey;
import com.nimbusds.jose.jwk.source.ImmutableJWKSet;
import com.nimbusds.jose.jwk.source.JWKSource;
import com.nimbusds.jose.proc.SecurityContext;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.core.annotation.Order;
import org.springframework.security.config.Customizer;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.EnableWebSecurity;
import org.springframework.security.config.annotation.web.configurers.oauth2.server.authorization.OAuth2AuthorizationServerConfigurer;
import org.springframework.security.crypto.factory.PasswordEncoderFactories;
import org.springframework.security.oauth2.core.*;
import org.springframework.security.oauth2.jwt.*;
import org.springframework.security.oauth2.server.authorization.client.*;
import org.springframework.security.oauth2.server.authorization.authentication.OAuth2ClientCredentialsAuthenticationToken;
import org.springframework.security.oauth2.server.authorization.settings.AuthorizationServerSettings;
import org.springframework.security.oauth2.server.authorization.token.JwtEncodingContext;
import org.springframework.security.oauth2.server.authorization.token.OAuth2TokenCustomizer;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.util.Assert;

import java.security.KeyPairGenerator;
import java.security.interfaces.RSAPrivateKey;
import java.security.interfaces.RSAPublicKey;
import java.util.List;
import java.util.UUID;

@Configuration
@EnableWebSecurity
public class SecurityConfiguration {

    @Bean
    @Order(1)
    public SecurityFilterChain authorizationServer(HttpSecurity http) throws Exception {
        var authorization = new OAuth2AuthorizationServerConfigurer();
        http.securityMatcher(authorization.getEndpointsMatcher())
                .with(authorization, Customizer.withDefaults())
                .authorizeHttpRequests(auth -> auth.anyRequest().authenticated());
        return http.build();
    }

    @Bean
    @Order(2)
    public SecurityFilterChain resourceServer(HttpSecurity http,
            @Value("${demo.oauth.issuer}") String issuer,
            @Value("${demo.oauth.resource}") String resource) throws Exception {
        http.authorizeHttpRequests(auth -> auth
                        .requestMatchers("/.well-known/oauth-protected-resource").permitAll()
                        .requestMatchers("/mcp").hasAuthority("SCOPE_mcp.access")
                        .anyRequest().denyAll())
                .oauth2ResourceServer(oauth -> oauth.jwt(Customizer.withDefaults())
                        .protectedResourceMetadata(metadata -> metadata.protectedResourceMetadataCustomizer(
                                claims -> claims.resource(resource).authorizationServer(issuer)
                                        .scope("mcp.access").bearerMethod("header")))
                        .authenticationEntryPoint((request, response, failure) -> {
                            response.setHeader("WWW-Authenticate",
                                    "Bearer resource_metadata=\"" + issuer + "/.well-known/oauth-protected-resource\"");
                            response.sendError(401);
                        }))
                // MCP POSTs use bearer tokens, not cookie-based authentication.
                .csrf(csrf -> csrf.ignoringRequestMatchers("/mcp"));
        return http.build();
    }

    @Bean
    public RSAKey signingKey() throws Exception {
        var generator = KeyPairGenerator.getInstance("RSA");
        generator.initialize(2048);
        var pair = generator.generateKeyPair();
        return new RSAKey.Builder((RSAPublicKey) pair.getPublic())
                .privateKey((RSAPrivateKey) pair.getPrivate()).keyID(UUID.randomUUID().toString()).build();
    }

    @Bean
    public JWKSource<SecurityContext> jwkSource(RSAKey key) {
        return new ImmutableJWKSet<>(new JWKSet(key));
    }

    @Bean
    public JwtDecoder jwtDecoder(RSAKey key, @Value("${demo.oauth.issuer}") String issuer,
            @Value("${demo.oauth.resource}") String resource) throws Exception {
        var decoder = NimbusJwtDecoder.withPublicKey(key.toRSAPublicKey()).build();
        decoder.setJwtValidator(new DelegatingOAuth2TokenValidator<>(
                JwtValidators.createDefaultWithIssuer(issuer),
                new JwtClaimValidator<List<String>>("aud", audience -> audience != null && audience.contains(resource))));
        return decoder;
    }

    @Bean
    public OAuth2TokenCustomizer<JwtEncodingContext> resourceAudience(
            @Value("${demo.oauth.resource}") String resource) {
        return context -> {
            if (!(context.getAuthorizationGrant() instanceof OAuth2ClientCredentialsAuthenticationToken grant)
                    || !resource.equals(grant.getAdditionalParameters().get("resource"))) {
                throw new OAuth2AuthenticationException(new OAuth2Error("invalid_target",
                        "The resource parameter must identify this MCP endpoint", null));
            }
            context.getClaims().audience(List.of(resource));
        };
    }

    @Bean
    public RegisteredClientRepository registeredClientRepository(
            @Value("${demo.oauth.client-id}") String clientId,
            @Value("${demo.oauth.client-secret}") String clientSecret) {
        Assert.hasText(clientId, "demo.oauth.client-id must not be blank");
        Assert.hasText(clientSecret, "demo.oauth.client-secret must not be blank");
        var client = RegisteredClient.withId(UUID.randomUUID().toString())
                .clientId(clientId)
                .clientSecret(PasswordEncoderFactories.createDelegatingPasswordEncoder().encode(clientSecret))
                .clientAuthenticationMethod(ClientAuthenticationMethod.CLIENT_SECRET_BASIC)
                .authorizationGrantType(AuthorizationGrantType.CLIENT_CREDENTIALS)
                .scope("mcp.access")
                .build();
        return new InMemoryRegisteredClientRepository(client);
    }

    @Bean
    public AuthorizationServerSettings authorizationServerSettings(
            @Value("${demo.oauth.issuer}") String issuer) {
        return AuthorizationServerSettings.builder().issuer(issuer).build();
    }
}
