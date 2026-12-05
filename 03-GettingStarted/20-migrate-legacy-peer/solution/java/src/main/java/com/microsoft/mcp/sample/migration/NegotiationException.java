package com.microsoft.mcp.sample.migration;

/**
 * Why the client couldn't settle on a protocol revision it's allowed to use. Each
 * subclass names one outcome of the lab's policy, so a test can assert the reason and not
 * just "something failed".
 */
public abstract class NegotiationException extends RuntimeException {

	private static final long serialVersionUID = 1L;

	NegotiationException(String message, Throwable cause) {
		super(message, cause);
	}

	/** The peer looks legacy, but this client isn't allowed to fall back. */
	public static final class DowngradeRefused extends NegotiationException {

		private static final long serialVersionUID = 1L;

		public DowngradeRefused(String message, Throwable cause) {
			super(message, cause);
		}

	}

	/** The peer is modern, but it shares no modern version with this client. */
	public static final class NoMutualVersion extends NegotiationException {

		private static final long serialVersionUID = 1L;

		public NoMutualVersion(String message, Throwable cause) {
			super(message, cause);
		}

	}

	/** The peer answered with a recognized modern error, so falling back won't help. */
	public static final class ModernPeer extends NegotiationException {

		private static final long serialVersionUID = 1L;

		public ModernPeer(String message, Throwable cause) {
			super(message, cause);
		}

	}

	/** The peer refused on permissions or auth. That says nothing about its era. */
	public static final class PermissionDenied extends NegotiationException {

		private static final long serialVersionUID = 1L;

		public PermissionDenied(String message, Throwable cause) {
			super(message, cause);
		}

	}

	/** The peer never gave a usable answer, even after any fallback. */
	public static final class PeerUnavailable extends NegotiationException {

		private static final long serialVersionUID = 1L;

		public PeerUnavailable(String message, Throwable cause) {
			super(message, cause);
		}

	}

	/** The trace doesn't prove that the required modern revision ran. */
	public static final class SilentDowngrade extends NegotiationException {

		private static final long serialVersionUID = 1L;

		public SilentDowngrade(String message) {
			super(message, null);
		}

	}

}
