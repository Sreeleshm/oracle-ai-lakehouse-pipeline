from ai.chat.chatbot import ask_database

question = input("Ask a question :")

response = ask_database(question)


print("\n========== AI RESPONSE ==========\n")

print("Status:")

print(response.status)

if response.status == "SUCCESS":

    print("\nAnswer:\n")

    print(response.answer)

    print("\nGenerated SQL:\n")

    print(response.validated_sql)

    print("\nRows Returned:")

    print(response.row_count)

    if response.show_table:

        print("\nReturned Data:\n")

        print(response.dataframe)
    
    if response.chart and response.chart.generated:

        print("\nChart Generated Successfully.")

        print(f"Chart Type : {response.chart.chart_type}")

        print(f"Chart Title: {response.chart.chart_title}")

        print(f"Chart File : {response.chart.chart_file}")

    else:

        print("\nNo chart generated.")

    print(f"\nExecution Time: {response.execution_time} seconds")

else:

    print(response.error)
