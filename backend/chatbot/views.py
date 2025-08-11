from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.authentication import JWTAuthentication

from .models import ChatHistory
from .serializers import ChatHistorySerializer, UserSerializer
from chatbot.flan_model import generate_response  # your AI logic here


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class TokenObtainPairView(TokenObtainPairView):
    # you can extend or use default SimpleJWT view directly
    pass


class ChatHistoryListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    serializer_class = ChatHistorySerializer

    def get_queryset(self):
        return ChatHistory.objects.filter(user=self.request.user).order_by("created_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class AnalyzeView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]

    def post(self, request):
        user = request.user
        task = request.data.get("task")
        input_data = request.data.get("input")

        if not task or not input_data:
            return Response(
                {"error": "Task and input data are required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Call your AI function here
        bot_response = generate_response(task, input_data)

        # Save chat history
        ChatHistory.objects.create(
            user=user, user_input=str(input_data), bot_response=bot_response
        )

        return Response({"result": bot_response}, status=status.HTTP_200_OK)