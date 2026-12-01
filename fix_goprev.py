import re
t = open('generate_notes.py', encoding='utf-8').read()

# Find goPrev function and replace it completely
# Pattern: function goPrev(){ ... } up to next function
pattern = r"function goPrev\(\)\{.*?\\n\}"
# Safer: find start and end by counting braces
start = t.find("function goPrev()")
if start == -1:
    print("goPrev NOT FOUND")
else:
    # find opening brace
    brace = t.find("{", start)
    depth = 0
    end = brace
    for k in range(brace, len(t)):
        if t[k] == "{":
            depth += 1
        if t[k] == "}":
            depth -= 1
            if depth == 0:
                end = k + 1
                break
    old = t[start:end]
    print("OLD goPrev found, length", len(old))

    new = """function goPrev(){
  if(typeof i !== 'undefined'){
    if(i > 0){
      i--;
      show();
      return;
    }
  }
  if(typeof current !== 'undefined'){
    if(current > 0){
      current--;
      show();
      return;
    }
  }
}"""

    t = t[:start] + new + t[end:]
    open('generate_notes.py','w', encoding='utf-8').write(t)
    print("FIXED goPrev - clean version, no &&")

