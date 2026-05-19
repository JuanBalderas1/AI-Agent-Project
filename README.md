-- OVERVIEW --
This was an assigned project from Boot.Dev. It is a Python-based AI agent that uses Google's Gemini LLM
to autonomously identify and fix bugs in a codebase. It utilizes function calling to read files, write
code, and execute tests within a specialized environment. 


-- FEATURES --
+ Automated Debugging: Analyzes error logs and source code to propose fixes.
+ Tool Integration: Uses a suite of tools for file I/O and shell execution.
+ Safety Loop: Implements a structured loop to prevent the agent from running indefinitely.


-- PREREQUISITES --
+ Python 3.10+
+ Google Gemini API Key


-- INSTALLATION -- 
  git clone https://github.com/JuanBalderas1/AI-Agent-Project
  cd AI-Agent-Project
  pip install -r requirements.txt

-- USAGE --
1. Set your API_KEY environment variable
2. Place the code you want to debug in the workspace/ directory.
3. Run the agent:

   python main.py


-- WARNING --
THIS AGENT HAS THE CAPABILITY TO EXECUTE SHELL COMMANDS AND MODIFY FILES. IT SHOULD ONLY BE RUN
IN CONTROLLED ENVIRONMENTS OR ON CODEBASES THAT ARE FULLY BACKED UP VIA VERSION CONTROL.
