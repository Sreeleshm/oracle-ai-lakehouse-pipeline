from ai.chat.chatbot import ask_database

conversation_id = None

print("Type 'exit' to quit.\n")

while True:

    question = input("Ask a question: ")

    if question.lower() == "exit":
        break

    response = ask_database(
        question=question,
        conversation_id=conversation_id
    )

    # Save conversation id for next request
    conversation_id = response.conversation_id

    print("\n==============================")
    print("Conversation:", conversation_id)
    print("Status:", response.status)

    if response.status == "SUCCESS":

        print("\nAnswer:\n")
        print(response.answer)

        print("\nGenerated SQL:\n")
        print(response.validated_sql)

        print("\nRows Returned:", response.row_count)

        if response.show_table:
            print("\nReturned Data:\n")
            print(response.dataframe)

        if response.chart and response.chart.generated:
            print("\nChart Generated Successfully")
            print("Chart Type :", response.chart.chart_type)
            print("Chart Title:", response.chart.chart_title)
            print("Chart File :", response.chart.chart_file)

        else:
            print("\nNo chart generated.")

        print(f"\nExecution Time: {response.execution_time} sec")

    else:

        print("\nERROR:")
        print(response.error)

    print("==============================\n")