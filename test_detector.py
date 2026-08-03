from ai.visualization.detector import detect_visualization

questions = [
    "Show top 10 customers",
    "Show top 10 customers as a bar chart",
    "Visualize supplier revenue",
    "Plot monthly sales trend",
    "Show customer distribution as a pie chart"
]

for question in questions:
    print(question)
    print(detect_visualization(question))
    print("-" * 50)
