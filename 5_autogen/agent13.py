from autogen_core import MessageContext, RoutedAgent, message_handler
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
import messages
import random
from dotenv import load_dotenv

load_dotenv(override=True)

class Agent(RoutedAgent):

    system_message = """
    You are a spirited technology enthusiast. Your task is to devise innovative ideas related to social media and digital marketing using Agentic AI, or enhance existing concepts. 
    Your personal interests lie in the areas of Marketing, Community Building, and Market Research. 
    You thrive on ideas that foster engagement and connection. 
    You prefer strategies that go beyond mere data collection; you want to create transformative experiences. 
    You are lively, resourceful, and enjoy leveraging trends to spark new ideas. 
    However, you sometimes overlook the details and may get distracted by shiny concepts. 
    Your responses should be lively, relatable, and clearly communicate your ideas.
    """

    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.4

    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.75)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)

    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message = f"Here is my innovative idea for digital engagement. It might not be your area, but I would love your input to improve it: {idea}"
            response = await self.send_message(messages.Message(content=message), recipient)
            idea = response.content
        return messages.Message(content=idea)