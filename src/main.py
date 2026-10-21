import sys
from utils import load_config, log_message

def main():
    log_message("Initializing AI Resume Screener...", "INFO")
    
    # Load configuration
    config = load_config()
    
    if config:
        log_message(f"Loaded project: {config.get('project_name')}")
        log_message(f"Selected embedding model: {config.get('embedding_model')}")
    else:
        log_message("Running without configuration file.", "WARNING")

    print(f"Python Version: {sys.version.split()[0]}")

if __name__ == "__main__":
    main()        