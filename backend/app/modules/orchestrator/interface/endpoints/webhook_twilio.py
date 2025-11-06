from app.modules.orchestrator.interface.orchestrator_router import router
from app.modules.orchestrator.domain.use_cases.analyze_message_and_send import AnalyzeAndSendMessageCase

from app.modules.orchestrator.interface.dependencies import get_analyze_and_send_message_case

from fastapi import status, Depends, Form, Request
from fastapi.responses import Response

@router.post(
    "/webhook/twilio",
    status_code=status.HTTP_200_OK
    )
async def twilio_webhook(
    From: str = Form(...),
    Body: str = Form(...),
    case: AnalyzeAndSendMessageCase = Depends(get_analyze_and_send_message_case)
):
    try:
        response_str = await case.execute(From, Body)

        twiml_response = f"""
        <Response>
            <Message to="{From}">
                {response_str}
            </Message>
        </Response>
        """.strip()

        return Response(
            content=twiml_response,
            media_type="application/xml",
            status_code=status.HTTP_200_OK
        )

    except Exception as e:
        error_xml = f"""
        <Response>
            <Message>
                Ocurrió un error procesando tu mensaje. Inténtalo nuevamente más tarde. {str(e)}
            </Message>
        </Response>
        """.strip()
        return Response(
            content=error_xml,
            media_type="application/xml",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
