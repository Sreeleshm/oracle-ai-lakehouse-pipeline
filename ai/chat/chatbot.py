import time
import uuid
from datetime import datetime

from ai.context.request_context import RequestContext

from utils.logging_context import (
    set_request_context,
    clear_request_context
)
from utils.logger import logger

from ai.prompts.sql_prompt import build_prompt
from ai.prompts.answer_prompt import build_answer_prompt

from ai.llm.llm_client import ask_llm

from ai.sql.validator import validate_sql
from ai.sql.executor import execute_sql

from ai.visualization.detector import detect_visualization
from ai.visualization.generator import generate_visualization

from ai.models.chart_response import ChartResponse
from ai.models.ai_response import AIResponse

from ai.conversation import (
    ConversationManager,
    ConversationMemory
)


conversation_manager = ConversationManager()
conversation_memory = ConversationMemory()


def ask_database(question, conversation_id=None):

    # -------------------------------------------------------------
    # Get/Create Conversation Session
    # -------------------------------------------------------------
    session = conversation_manager.get_or_create_session(
        conversation_id
    )

    # -------------------------------------------------------------
    # Create Request Context
    # -------------------------------------------------------------
    request_context = RequestContext(
        request_id=f"REQ-{uuid.uuid4().hex[:8].upper()}",
        username="SYSTEM",
        start_time=datetime.now()
    )

    set_request_context(request_context)

    logger.info("========== AI Request Started ==========")

    start_time = time.time()

    try:

        logger.info(f"Conversation ID : {session.conversation_id}")

        logger.info(f"User Question : {question}")

        # ---------------------------------------------------------
        # Build Conversation Context
        # ---------------------------------------------------------

        logger.info("Building conversation context...")

        conversation_context = conversation_memory.build_context(
            session
        )

        if conversation_context:

            logger.info("Conversation context generated.")

            logger.info(conversation_context)

        else:

            logger.info("No previous conversation found.")

        # ---------------------------------------------------------
        # SQL Prompt
        # ---------------------------------------------------------

        logger.info("Building SQL prompt...")

        sql_prompt = build_prompt(
            user_question=question,
            conversation_context=conversation_context
        )

        # ---------------------------------------------------------
        # Generate SQL
        # ---------------------------------------------------------

        logger.info("Generating SQL using configured LLM...")

        generated_sql = ask_llm(sql_prompt)

        logger.info("Generated SQL:")

        logger.info(generated_sql)

        # ---------------------------------------------------------
        # Validate SQL
        # ---------------------------------------------------------

        logger.info("Validating SQL...")

        validated_sql = validate_sql(
            generated_sql
        )

        # ---------------------------------------------------------
        # Execute SQL
        # ---------------------------------------------------------

        logger.info("Executing SQL...")

        dataframe = execute_sql(
            validated_sql
        )

        # ---------------------------------------------------------
        # Detect Visualization
        # ---------------------------------------------------------

        logger.info("Detecting visualization request...")

        visualization = detect_visualization(
            question
        )

        if visualization.show_chart:

            logger.info("Generating visualization...")

            chart = generate_visualization(

                question,

                dataframe,

                visualization

            )

        else:

            chart = ChartResponse(
                generated=False
            )

        # ---------------------------------------------------------
        # Business Answer
        # ---------------------------------------------------------

        logger.info("Building answer prompt...")

        answer_prompt = build_answer_prompt(
            question,
            dataframe
        )

        logger.info("Generating business answer...")

        answer = ask_llm(
            answer_prompt
        )

        # ---------------------------------------------------------
        # Execution Time
        # ---------------------------------------------------------

        execution_time = round(
            time.time() - start_time,
            2
        )

        # ---------------------------------------------------------
        # Update Conversation
        # ---------------------------------------------------------

        session.add_user_message(
            question
        )

        session.update_state(
            question=question,
            sql=validated_sql,
            dataframe=dataframe,
            visualization=visualization,
            chart=chart
        )

        session.add_assistant_message(
            answer
        )

        # ---------------------------------------------------------
        # Build Response
        # ---------------------------------------------------------

        response = AIResponse(

            conversation_id=session.conversation_id,

            question=question,

            generated_sql=generated_sql,

            validated_sql=validated_sql,

            dataframe=dataframe,

            answer=answer,

            row_count=len(dataframe),

            status="SUCCESS",

            show_table=not dataframe.empty,

            execution_time=execution_time,

            chart=chart,

            error=None,

            conversation_log=[]
        )

        logger.info(
            f"Execution completed in {execution_time} seconds."
        )

        logger.info("========== AI Request Finished ==========")

        return response

    except Exception as error:

        logger.exception(
            f"AI request failed: {error}"
        )

        execution_time = round(
            time.time() - start_time,
            2
        )

        return AIResponse(

            conversation_id=session.conversation_id,

            question=question,

            generated_sql="",

            validated_sql="",

            dataframe=None,

            answer="",

            row_count=0,

            status="FAILED",

            show_table=False,

            execution_time=execution_time,

            chart=None,

            error=str(error),

            conversation_log=[]
        )

    finally:

        clear_request_context()