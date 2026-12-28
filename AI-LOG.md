1. AI used: ChatGPT for guidance; Qwen2.5-Coder 1.5B through Ollama for local AI code explanations.
2. Useful prompt: Asking Qwen to explain Python errors using exact code evidence instead of guessing.
3. AI mistake: It initially suggested unrelated errors like division by zero. You checked the actual code and corrected the prompt.
4. Your decision: Choosing Python AST for static analysis because it can inspect code structure without executing submitted code.
5. Testing: Six analyzer tests passed, and the visualizer test passed.