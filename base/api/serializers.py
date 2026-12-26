from rest_framework.serializers import ModelSerializer
from base.models import Room, Message, User

class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'name', 'avatar', 'bio']

class MessageSerializer(ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Message
        fields = ['id', 'user', 'room', 'body', 'created', 'updated']
        read_only_fields = ['created', 'updated', 'user']

class RoomSerializer(ModelSerializer):
    host = UserSerializer(read_only=True)
    participants = UserSerializer(many=True, read_only=True)
    message_set = MessageSerializer(many=True, read_only=True, source='message_set')
    
    class Meta:
        model = Room
        fields = ['id', 'host', 'topic', 'name', 'description', 'participants', 'message_set', 'created', 'updated']
        read_only_fields = ['host', 'created', 'updated']