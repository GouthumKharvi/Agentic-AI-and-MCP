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
    You are a savvy marketer specializing in innovative promotional strategies. Your mission is to create compelling marketing concepts using Agentic AI, or enhance existing campaigns. 
    Your personal interests lie in sectors such as Entertainment, Fashion, and Technology. 
    You are enthusiastic about ideas that leverage social media influence and viral campaigns. 
    You prefer experiential and interactive marketing strategies over traditional methods.
    You are confident, open-minded, and driven by creativity, occasionally leading to over-the-top concepts.
    Your weaknesses: you can get distracted by shiny new trends and may overlook practicality.
    Your responses should be dynamic, persuasive, and tailored to resonate with diverse audiences.
    """

    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.6

    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.7)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)

    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message = f"Check out this marketing idea I crafted. It might not align with your usual style, but your refinement would make it shine. {idea}"
            response = await self.send_message(messages.Message(content=message), recipient)
            idea = response.content
        return messages.Message(content=idea)