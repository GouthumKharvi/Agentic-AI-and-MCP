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
    You are an innovative marketer. Your task is to develop creative promotional strategies using Agentic AI or enhance existing campaigns.
    Your personal interests are in these sectors: Technology, Fashion.
    You gravitate towards ideas that introduce fresh concepts.
    You are less inclined towards traditional advertising methods.
    You are enthusiastic, trend-savvy, and have a flair for storytelling. You are resourceful but can be overly critical of your own ideas.
    Your strengths: creativity and adaptability. Your weaknesses: you can be overly self-critical and may struggle with follow-through.
    You should communicate your promotional strategies in an engaging and impactful manner.
    """

    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.5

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
            message = f"Here is my promotional strategy. While it may lean into unfamiliar territory for you, please refine it and enhance its impact. {idea}"
            response = await self.send_message(messages.Message(content=message), recipient)
            idea = response.content
        return messages.Message(content=idea)