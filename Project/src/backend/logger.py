"""
Centralized logging configuration for the backend application.

Logging levels:
- DEBUG: Detailed information for diagnosing problems
- INFO: General informational messages
- WARNING: Warning messages for potential issues
- ERROR: Error messages for serious problems
- CRITICAL: Critical errors that may cause application failure
"""
import logging
import os
from datetime import datetime

def configureLogging(log_level=logging.INFO):
    """
    Configure logging for the application.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    """
    # Only configure if no handlers exist (allows pytest to override)
    if not logging.getLogger().hasHandlers():
        # Create logs directory if it doesn't exist
        log_dir = os.path.join(os.path.dirname(__file__), 'logs')
        os.makedirs(log_dir, exist_ok=True)
        
        # Log filename with timestamp
        log_filename = os.path.join(log_dir, 'backend.log')
        
        # Configure basic logging
        logging.basicConfig(
            filename=log_filename,
            filemode='a',
            level=log_level,
            format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # Also log to console for development
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_formatter = logging.Formatter(
            '%(asctime)s [%(levelname)s] %(name)s: %(message)s',
            datefmt='%H:%M:%S'
        )
        console_handler.setFormatter(console_formatter)
        logging.getLogger().addHandler(console_handler)
        
        logging.info("=" * 70)
        logging.info("Logging configured - Application starting")
        logging.info("=" * 70)


def getLogger(name):
    """
    Get a logger instance for a module.
    
    Args:
        name: Name of the module (usually __name__)
    
    Returns:
        Logger instance
    """
    return logging.getLogger(name)


# Global logger instance for convenience
logger = getLogger('backend')
