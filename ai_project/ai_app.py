from flask import Flask,render_template,request,redirect,url_for,jsonify
from my_agents import agent_result, my_demo_agent,my_chat_agent
from templates import template1,template2

app=Flask(__name__)

@app.route("/", methods=["POST","GET"])
def demo():
   return render_template("index.html")

@app.route('/submit_form', methods=["POST"])
def submit_form():
  if request.method=="POST":
    input_prompt=request.form.get("search_input")
    try:
      #agent calling
      agent=my_demo_agent(input_prompt)
      result=agent_result(agent)
      #html content extraction
      if "```html" in result:
        #writing html data to file
        with open("templates/submit_form.html","w")as f:
          #cleaning raw string to html string
          clean_html_data=template2(result)
          #write html tring to html file 
          f.write(clean_html_data)
        print(template2(result))
        return render_template("submit_form.html")
      else:
        with open("templates/submit_form.html","w")as f:
          f.write(template1(result))
        return render_template("submit_form.html")
    except:
      with open("templates/submit_form.html","w")as f:
        error="""<h3>Server connecton has been loose,
        Sorry for the inconvinience</h3>"""
        print(error)
        f.write(template1(error))
        print(template1(error))
      return render_template("submit_form.html")
      

@app.route("/chat", methods=["POST","GET"])
def chat():
  return render_template("chat_new.html")

@app.route('/send_message', methods=['POST'])
def send_message():
    if request.method == 'POST':
        message_text = request.form.get('message') # Get the 'message' input value
        user = "Friend" # Replace with actual user logic
        # Process the message (e.g., save to a database, broadcast to other users)
        print(f"Received message: {message_text}")
        try:
          agent=my_chat_agent(message_text)
          chat_agent_reply=agent_result(agent)
          # Return a JSON response
          return jsonify({
            'status': 'success',
            'user': user,
            'message': message_text,
            'agent_reply' : chat_agent_reply
             })
        except:
            return jsonify({
              "agent_reply":"Sorry!, Server is in offline",
              "user" : user,
              "status" : "failed"
            })
    return jsonify({'status': 'error'}), 400
  
if __name__ == "__main__":
    app.run(debug=True)