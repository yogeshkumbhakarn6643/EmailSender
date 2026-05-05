from rest_framework.views import APIView
from rest_framework.response import Response
from .tasks import send_email_task

class SendMailView(APIView):
    def get(self, request):
        email = request.GET.get("email")
        send_email_task.delay(email)
        # send_email_task.delay("yogeshkasar0411@gmail.com")
        return Response({"message": "Email task triggered"})