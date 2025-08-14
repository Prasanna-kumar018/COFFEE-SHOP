from flask import Flask, request, jsonify
from flask_cors import CORS
from agents import (GuardAgent,
                    ClassificationAgent,
                    DetailsAgent,
                    OrderTakingAgent,
                    RecommendationAgent,
                    AgentProtocol
                    )
import os
import pathlib
folder_path = pathlib.Path(__file__).parent.resolve()
# Initialize Flask app
app = Flask(__name__)
CORS(app)

@app.route("/chat", methods=["POST"])
def chat():
    guard_agent = GuardAgent()
    classification_agent = ClassificationAgent()
    recommendation_agent = RecommendationAgent(
        os.path.join(folder_path,'recommendation_objects/apriori_recommendations.json'),
        os.path.join(folder_path,'recommendation_objects/popularity_recommendation.csv'))
    agent_dict: dict[str, AgentProtocol] = {
        "details_agent": DetailsAgent(),
        "order_taking_agent": OrderTakingAgent(recommendation_agent),
        "recommendation_agent": recommendation_agent
    }
    try:
        # Get user input from request JSON
        
        data = request.get_json()
        print(data)

        if not data or "input" not in data:
            return jsonify({"error": "Invalid request. 'input' field is required"}), 400
        
        messages = data['input']['messages']
        # Get user input

        # # Get GuardAgent's response
        guard_agent_response = guard_agent.get_response(messages)
        if guard_agent_response["memory"]["guard_decision"] == "not allowed":
            print("response",guard_agent_response)
            return jsonify(guard_agent_response)
        
        # Get ClassificationAgent's response
        classification_agent_response = classification_agent.get_response(messages)
        chosen_agent=classification_agent_response["memory"]["classification_decision"]
        print("Chosen Agent: ", chosen_agent)

        # Get the chosen agent's response
        agent = agent_dict[chosen_agent]
        response = agent.get_response(messages)
        print("response",response)
        return jsonify(response)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    print("Server Started....")
    app.run(debug=True)
