def template1(input_text):
  html_template=f"""
  <!DOCTYPE html>
  <html>
      <head>
           <title> your details </title>
      </head>
     <body>
          <p> {input_text} </p>
          <br><br>
          <a href="/"><h1>Home</h1></a>
     </body>
  </html>
  """
  return html_template


def template2(input_text):
  cln_data=input_text.split("```html")[1].split("```")[0].rstrip().rstrip("</html>").rstrip().rstrip("</body>")
  html_template=f"""
  {cln_data}
  <h1> Go to Home </h1> 
  <a href='/'><h1>Home</h1> </a>
  </body>
  </html>
  """
  return html_template

