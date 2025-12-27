name=input("Enter Name:")
if len(name)<3:
    print("Error: username atleast have 3 characters");
else:
    template="Hello <<UserName>>, How are you?"
    result=template.replace("<<UserName>>", name)
    print(result)