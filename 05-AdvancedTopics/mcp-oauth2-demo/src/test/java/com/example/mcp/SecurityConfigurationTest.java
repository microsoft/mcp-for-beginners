package com.example.mcp;

import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertEquals;

import com.nimbusds.jose.JWSAlgorithm;
import com.nimbusds.jose.JWSHeader;
import com.nimbusds.jose.crypto.RSASSASigner;
import com.nimbusds.jose.jwk.RSAKey;
import com.nimbusds.jwt.JWTClaimsSet;
import com.nimbusds.jwt.SignedJWT;
import org.junit.jupiter.api.Test;
import org.springframework.security.oauth2.jwt.JwtValidationException;

import java.time.Instant;
import java.util.Date;

class SecurityConfigurationTest {

    private final SecurityConfiguration configuration = new SecurityConfiguration();

    @Test
    void rejectsBlankClientId() {
        assertThrows(
                IllegalArgumentException.class,
                () -> configuration.registeredClientRepository(" ", "local-secret"));
    }

    @Test
    void rejectsBlankClientSecret() {
        assertThrows(
                IllegalArgumentException.class,
                () -> configuration.registeredClientRepository("mcp-client", ""));
    }

    @Test
    void acceptsOnlyTheConfiguredIssuerAndMcpAudience() throws Exception {
        String issuer = "http://127.0.0.1:8081";
        String resource = issuer + "/mcp";
        var key = configuration.signingKey();
        var decoder = configuration.jwtDecoder(key, issuer, resource);
        assertEquals(resource, decoder.decode(token(key, issuer, resource)).getAudience().getFirst());
        assertThrows(JwtValidationException.class,
                () -> decoder.decode(token(key, issuer, "https://example.invalid")));
        assertThrows(JwtValidationException.class,
                () -> decoder.decode(token(key, "https://example.invalid", resource)));
    }

    private String token(RSAKey key, String issuer, String audience) throws Exception {
        var claims = new JWTClaimsSet.Builder().issuer(issuer).audience(audience)
                .issueTime(Date.from(Instant.now()))
                .expirationTime(Date.from(Instant.now().plusSeconds(60))).build();
        var jwt = new SignedJWT(new JWSHeader(JWSAlgorithm.RS256), claims);
        jwt.sign(new RSASSASigner(key));
        return jwt.serialize();
    }
}