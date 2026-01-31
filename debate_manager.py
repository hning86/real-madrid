import asyncio
import uuid
import os
from dotenv import load_dotenv

# Load environment variables before importing agents
load_dotenv()

from typing import List, Dict, AsyncGenerator
from agents import gemini_fan, gpt_fan
from google.adk import Runner
from google.adk.sessions.in_memory_session_service import InMemorySessionService
from google.genai import types

class DebateManager:
    def __init__(self):
        self.history: List[Dict[str, str]] = []
        self.session_service = InMemorySessionService()
        self.session_id = str(uuid.uuid4())
        self.user_id = "debate_user"
        
        # Initialize runners for both agents
        self.gemini_runner = Runner(
            agent=gemini_fan,
            app_name="debate_app",
            session_service=self.session_service,
            auto_create_session=True
        )
        self.gpt_runner = Runner(
            agent=gpt_fan,
            app_name="debate_app",
            session_service=self.session_service,
            auto_create_session=True
        )

    async def _get_agent_response(self, runner: Runner, text: str) -> str:
        """Helper to run an agent via its runner and return the full response text."""
        new_message = types.Content(parts=[types.Part(text=text)])
        response_text = ""
        async for event in runner.run_async(
            user_id=self.user_id,
            session_id=self.session_id,
            new_message=new_message
        ):
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        response_text += part.text
        return response_text

    async def run_debate(self, topic: str, rounds: int = 3) -> AsyncGenerator[Dict[str, str], None]:
        """
        Runs a debate between the two agents for a specified number of rounds.
        Yields each turn's speaker and text.
        """
        # Initial provocation or topic setting
        current_context = f"Topic: {topic}. Remember, Real Madrid lost to Benfica."
        
        # Round 0: Start with Real Madrid fan complaining about the topic/loss
        text = await self._get_agent_response(self.gemini_runner, current_context)
        self.history.append({"agent": gemini_fan.name, "text": text})
        yield {"agent": gemini_fan.name, "text": text}

        for _ in range(rounds):
            # Benfica fan responds to Real Madrid fan
            text = await self._get_agent_response(self.gpt_runner, self.history[-1]["text"])
            self.history.append({"agent": gpt_fan.name, "text": text})
            yield {"agent": gpt_fan.name, "text": text}

            # Real Madrid fan responds to Benfica fan
            text = await self._get_agent_response(self.gemini_runner, self.history[-1]["text"])
            self.history.append({"agent": gemini_fan.name, "text": text})
            yield {"agent": gemini_fan.name, "text": text}

async def main():
    # Simple CLI test
    manager = DebateManager()
    print("--- Starting Debate ---")
    async for turn in manager.run_debate("The legitimacy of the referee's decisions in the last match"):
        print(f"[{turn['agent']}]: {turn['text']}")
        print("-" * 20)

if __name__ == "__main__":
    asyncio.run(main())
