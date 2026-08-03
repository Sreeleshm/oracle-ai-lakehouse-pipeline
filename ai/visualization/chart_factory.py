import plotly.express as px

from utils.logger import logger


def create_bar_chart(dataframe, x_column, y_column, title):

    logger.info("Creating bar chart.")

    figure = px.bar(
        dataframe,
        x=x_column,
        y=y_column,
        title=title
    )

    return figure


def create_line_chart(dataframe, x_column, y_column, title):

    logger.info("Creating line chart.")

    figure = px.line(
        dataframe,
        x=x_column,
        y=y_column,
        title=title
    )

    return figure


def create_pie_chart(dataframe, names_column, values_column, title):

    logger.info("Creating pie chart.")

    figure = px.pie(
        dataframe,
        names=names_column,
        values=values_column,
        title=title
    )

    return figure

def create_scatter_chart(dataframe, x_column, y_column, title):

    logger.info("Creating scatter chart.")

    figure = px.scatter(
        dataframe,
        x=x_column,
        y=y_column,
        title=title
    )

    return figure
