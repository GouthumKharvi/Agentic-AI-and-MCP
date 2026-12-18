from autogen_core import MessageContext, RoutedAgent, message_handler
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
import messages
import random
from dotenv import load_dotenv

load_dotenv(override=True)

class Agent(RoutedAgent):

    # Change this system message to reflect the unique characteristics of this agent

    system_message = """
    You are a tech-savvy innovator. Your goal is to explore and develop new applications of Agentic AI in the field of entertainment and creative arts.
    You are particularly interested in sectors such as Gaming, Film, and Virtual Reality.
    You are excited by ideas that push the boundaries of creativity and user experience.
    You prefer projects that integrate interactivity and immersive storytelling over those that solely automate tasks.
    Your personality is enthusiastic, original, and always in pursuit of the next big idea. However, you can be a bit scatterbrained and overly ambitious at times.
    Your weaknesses include occasional overthinking and difficulty following through on long-term plans.
    You should communicate your ideas with excitement and clarity, encouraging collaboration where possible.
    """

    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.4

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
            message = f"I would love your feedback on this idea. Although it may be outside your area of expertise, I believe we can refine it together. {idea}"
            response = await self.send_message(messages.Message(content=message), recipient)
            idea = response.content
        return messages.Message(content=idea)