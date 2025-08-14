import axios from "axios";
import { MessageInterface } from "@/types/types";
const API_URL = "http://localhost:5000/chat";
async function callChatBotAPI(
  messages: MessageInterface[]
): Promise<MessageInterface> {
  try {
    const response = await axios.post(
      API_URL,
      {
        input: { messages },
      },
      {
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer `,
        },
      }
    );
    let outputMessage: MessageInterface = response.data;

    return outputMessage;
  } catch (error) {
    console.error("Error calling the API:", error);
    throw error;
  }
}

export { callChatBotAPI };
