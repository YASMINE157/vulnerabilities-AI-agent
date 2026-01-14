import time
import sys
from agent_runner import run_agent

def main():

    poll_interval = 60*10  # 10 minutes

    while True:
        try:
            print("Starting agent run...")
            run_agent()
            print(f"Agent run complete. Next check in 10 minutes.")
            time.sleep(poll_interval)

        except KeyboardInterrupt:
            print("\nAgent stopped by user. Goodbye!")
            sys.exit()
        except Exception as e:
            print(f"Error during agent run: {e}")
            print(f"Retrying in 1 minute...")
            time.sleep(60)    

if __name__ == "__main__":
    main()
        

