package com.microsoft.mcp.sample.stateless;

import java.nio.file.Path;
import java.security.SecureRandom;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CountDownLatch;
import java.util.logging.Level;
import java.util.logging.Logger;

import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.server.HmacRequestStateCodec;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.transport.HttpServletMcpTransport;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import org.apache.catalina.Context;
import org.apache.catalina.LifecycleException;
import org.apache.catalina.Wrapper;
import org.apache.catalina.connector.Connector;
import org.apache.catalina.core.StandardContext;
import org.apache.catalina.startup.Tomcat;
import org.apache.tomcat.util.descriptor.web.FilterDef;
import org.apache.tomcat.util.descriptor.web.FilterMap;
import org.apache.tomcat.util.modeler.Registry;

/**
 * Two real SDK HTTP servers sharing application data, not MCP sessions. Without
 * {@code --http}, one server on stdio.
 */
public final class StatelessServer {

	// Held so the level isn't lost when the logger is garbage collected.
	private static final Logger TOMCAT_LOGGER = Logger.getLogger("org.apache");

	private StatelessServer() {
	}

	static McpServer create(BasketTools.Store store, String replica, byte[] stateKey) {
		return McpServer.builder()
			.serverInfo(Implementation.builder("Stateless basket " + replica, "1.0.0").build())
			.feature(ToolsFeature.ofSync(new BasketTools(store, replica)))
			// These tools never return input_required. If they did, every replica would need
			// the same key to open request state sealed by another replica.
			.requestStateCodec(HmacRequestStateCodec.builder()
				.key(stateKey)
				.principalExtractor(context -> context.get(BasketTools.CALLER_KEY) instanceof String owner ? owner
						: BasketTools.LOCAL_PROCESS)
				.build())
			.build();
	}

	private static byte[] newStateKey() {
		byte[] key = new byte[32];
		new SecureRandom().nextBytes(key);
		return key;
	}

	/** A running HTTP deployment: two replicas behind a round-robin gateway. */
	record Deployment(Gateway gateway, List<Tomcat> replicas) implements AutoCloseable {

		String url() {
			return "http://127.0.0.1:" + this.gateway.port() + "/mcp";
		}

		@Override
		public void close() throws LifecycleException {
			this.gateway.close();
			for (Tomcat tomcat : this.replicas) {
				tomcat.stop();
				tomcat.destroy();
			}
		}

	}

	static Deployment serveHttp(int port) throws Exception {
		TOMCAT_LOGGER.setLevel(Level.WARNING);
		// Two embedded Tomcats in one JVM would otherwise register clashing JMX names.
		Registry.disableRegistry();
		BasketTools.Store store = new BasketTools.Store();
		byte[] stateKey = newStateKey();
		List<String> names = List.of("A", "B");
		List<Tomcat> replicas = new ArrayList<>();
		List<Integer> ports = new ArrayList<>();
		try {
			for (String replica : names) {
				Tomcat tomcat = replica(create(store, replica, stateKey), replica);
				replicas.add(tomcat);
				ports.add(tomcat.getConnector().getLocalPort());
			}
			return new Deployment(new Gateway(port, names, ports), List.copyOf(replicas));
		}
		catch (Exception ex) {
			for (Tomcat tomcat : replicas) {
				tomcat.stop();
				tomcat.destroy();
			}
			throw ex;
		}
	}

	private static Tomcat replica(McpServer server, String replica) throws LifecycleException {
		Tomcat tomcat = new Tomcat();
		// Tomcat needs a scratch directory; keep it out of the working directory.
		tomcat.setBaseDir(Path.of(System.getProperty("java.io.tmpdir"), "mcp-for-beginners-17-java", replica)
			.toString());
		tomcat.getEngine().setName("replica-" + replica);
		Connector connector = new Connector();
		connector.setPort(0);
		connector.setProperty("address", "127.0.0.1");
		tomcat.setConnector(connector);

		Context context = tomcat.addContext("", null);
		if (context instanceof StandardContext standard) {
			// No web application is deployed, so skip leak checks that need --add-opens.
			standard.setClearReferencesThreadLocals(false);
			standard.setClearReferencesRmiTargets(false);
		}
		HttpServletMcpTransport transport = HttpServletMcpTransport.builder(server)
			.endpoint("/mcp")
			.contextExtractor(LocalBoundary::context)
			.httpHeaderValidator(LocalBoundary.HOST_VALIDATOR)
			.build();
		Wrapper wrapper = Tomcat.addServlet(context, "mcp", transport);
		wrapper.setAsyncSupported(true);
		context.addServletMapping("/*", "mcp");

		FilterDef boundary = new FilterDef();
		boundary.setFilterName("localBoundary");
		boundary.setFilter(new LocalBoundary());
		boundary.setAsyncSupported("true");
		context.addFilterDef(boundary);
		FilterMap mapping = new FilterMap();
		mapping.setFilterName("localBoundary");
		mapping.addURLPattern("/*");
		context.addFilterMap(mapping);

		tomcat.start();
		return tomcat;
	}

	public static void main(String[] args) throws Exception {
		boolean http = false;
		int port = 8017;
		for (int i = 0; i < args.length; i++) {
			switch (args[i]) {
				case "--http" -> http = true;
				case "--port" -> port = Integer.parseInt(args[++i]);
				default -> throw new IllegalArgumentException("Unknown argument: " + args[i]);
			}
		}
		if (!http) {
			// Blocks until the client closes stdin.
			new StdioMcpTransport(create(new BasketTools.Store(), "stdio", newStateKey()), McpJsonDefaults.getMapper())
				.start()
				.block();
			return;
		}
		Deployment deployment = serveHttp(port);
		CountDownLatch stopped = new CountDownLatch(1);
		Runtime.getRuntime().addShutdownHook(new Thread(() -> {
			try {
				deployment.close();
			}
			catch (LifecycleException ex) {
				System.err.println("Shutdown failed: " + ex.getMessage());
			}
			stopped.countDown();
		}));
		System.out.println("{\"url\":\"" + deployment.url() + "\"}");
		System.out.flush();
		stopped.await();
	}

}
