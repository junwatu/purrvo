#!/usr/bin/env python3
"""
Startup script for KittenTTS API server
"""

import uvicorn
import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser(description="Start KittenTTS API server")
    parser.add_argument(
        "--host",
        default="0.0.0.0",
        help="Host to bind to (default: 0.0.0.0)"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port to bind to (default: 8000)"
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=1,
        help="Number of worker processes (default: 1)"
    )
    parser.add_argument(
        "--reload",
        action="store_true",
        help="Enable auto-reload for development"
    )
    parser.add_argument(
        "--log-level",
        choices=["debug", "info", "warning", "error", "critical"],
        default="info",
        help="Log level (default: info)"
    )

    args = parser.parse_args()

    print(f"Starting KittenTTS API server...")
    print(f"Host: {args.host}")
    print(f"Port: {args.port}")
    print(f"Workers: {args.workers}")
    print(f"Reload: {args.reload}")
    print(f"Log level: {args.log_level}")
    print("-" * 50)

    try:
        uvicorn.run(
            "api:app",
            host=args.host,
            port=args.port,
            workers=args.workers if not args.reload else 1,  # reload doesn't work with multiple workers
            reload=args.reload,
            log_level=args.log_level,
            access_log=True
        )
    except KeyboardInterrupt:
        print("\nShutting down server...")
        sys.exit(0)
    except Exception as e:
        print(f"Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
