from app.app import process_request
def main():
    print("AI agent Active.(type 'exit' to quit)")
    while True:
        user_input=input("\nYou:").strip()
        if user_input.lower() in ["exit","quit","q"]:
            print("goodbye!")
            break
        if not user_input:
            continue
        response=process_request(user_input)
        print(f"Agent:{response}")
if __name__=="__main__":
    main()