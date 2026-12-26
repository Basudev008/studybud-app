from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.exceptions import NotFound, PermissionDenied, ValidationError
from base.models import Room, Message
from .serializers import RoomSerializer, MessageSerializer
import logging

logger = logging.getLogger(__name__)

@api_view(['GET'])
def getRoutes(request):
    """
    API documentation endpoint.
    Lists all available routes.
    """
    routes = [
        'GET /api',
        'GET /api/rooms',
        'GET /api/rooms/:id',
        'POST /api/rooms (authenticated)',
        'PUT /api/rooms/:id (authenticated)',
        'DELETE /api/rooms/:id (authenticated)',
        'GET /api/messages',
        'POST /api/messages (authenticated)',
        'DELETE /api/messages/:id (authenticated)',
    ]
    return Response(routes)

@api_view(['GET', 'POST'])
def getRooms(request):
    """
    GET: List all study rooms with pagination
    POST: Create a new room (authenticated users only)
    """
    if request.method == 'POST':
        # Check authentication for POST
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentication required'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        return createRoom(request)
    
    try:
        rooms = Room.objects.all()
        serializer = RoomSerializer(rooms, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        logger.error(f"Error fetching rooms: {str(e)}")
        return Response(
            {'error': 'Failed to fetch rooms'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['GET'])
def getRoom(request, pk):
    """
    Get a specific room by ID.
    Returns room details including messages and participants.
    """
    try:
        room = Room.objects.get(id=pk)
        serializer = RoomSerializer(room)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Room.DoesNotExist:
        logger.warning(f"Room with ID {pk} not found")
        return Response(
            {'error': 'Room not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        logger.error(f"Error fetching room {pk}: {str(e)}")
        return Response(
            {'error': 'Failed to fetch room'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def createRoom(request):
    """
    Create a new study room (authenticated users only).
    
    Required fields:
    - name: Room name (string, max 200 chars)
    - topic: Topic name (string, will be created if doesn't exist)
    - description: Room description (string, optional)
    """
    try:
        # Validate input
        name = request.data.get('name', '').strip()
        topic_name = request.data.get('topic', '').strip()
        description = request.data.get('description', '').strip()
        
        if not name:
            return Response(
                {'error': 'Room name is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if len(name) > 200:
            return Response(
                {'error': 'Room name must be 200 characters or less'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not topic_name:
            return Response(
                {'error': 'Topic is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create or get topic
        from base.models import Topic
        topic, _ = Topic.objects.get_or_create(name=topic_name)
        
        # Create room
        room = Room.objects.create(
            host=request.user,
            topic=topic,
            name=name,
            description=description
        )
        
        serializer = RoomSerializer(room)
        logger.info(f"Room '{name}' created by user {request.user.email}")
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    except Exception as e:
        logger.error(f"Error creating room: {str(e)}")
        return Response(
            {'error': 'Failed to create room'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def updateDeleteRoom(request, pk):
    """
    PUT: Update a room (host only)
    DELETE: Delete a room (host only)
    """
    try:
        room = Room.objects.get(id=pk)
    except Room.DoesNotExist:
        return Response(
            {'error': 'Room not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Check if user is room host
    if request.user != room.host:
        logger.warning(f"Unauthorized update attempt by {request.user.email} on room {pk}")
        return Response(
            {'error': 'You can only modify rooms you created'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    if request.method == 'PUT':
        try:
            name = request.data.get('name', '').strip()
            description = request.data.get('description', '').strip()
            topic_name = request.data.get('topic', '').strip()
            
            if name and len(name) <= 200:
                room.name = name
            
            if description:
                room.description = description
            
            if topic_name:
                from base.models import Topic
                topic, _ = Topic.objects.get_or_create(name=topic_name)
                room.topic = topic
            
            room.save()
            serializer = RoomSerializer(room)
            logger.info(f"Room {pk} updated by {request.user.email}")
            
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.error(f"Error updating room {pk}: {str(e)}")
            return Response(
                {'error': 'Failed to update room'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    elif request.method == 'DELETE':
        try:
            room.delete()
            logger.info(f"Room {pk} deleted by {request.user.email}")
            return Response(
                {'message': 'Room deleted successfully'},
                status=status.HTTP_204_NO_CONTENT
            )
        except Exception as e:
            logger.error(f"Error deleting room {pk}: {str(e)}")
            return Response(
                {'error': 'Failed to delete room'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

@api_view(['GET', 'POST'])
def getMessages(request):
    """
    GET: List all messages
    POST: Create a new message (authenticated users only)
    """
    if request.method == 'POST':
        # Check authentication for POST
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentication required'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        return createMessage(request)
    
    try:
        messages = Message.objects.all()
        serializer = MessageSerializer(messages, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        logger.error(f"Error fetching messages: {str(e)}")
        return Response(
            {'error': 'Failed to fetch messages'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def createMessage(request):
    """
    Create a new message in a room (authenticated users only).
    
    Required fields:
    - room_id: ID of the room
    - body: Message content (string, 1-5000 characters)
    """
    try:
        room_id = request.data.get('room_id')
        body = request.data.get('body', '').strip()
        
        if not room_id:
            return Response(
                {'error': 'Room ID is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not body:
            return Response(
                {'error': 'Message body is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if len(body) > 5000:
            return Response(
                {'error': 'Message must be 5000 characters or less'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            room = Room.objects.get(id=room_id)
        except Room.DoesNotExist:
            return Response(
                {'error': 'Room not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        message = Message.objects.create(
            user=request.user,
            room=room,
            body=body
        )
        
        # Add user to room participants
        room.participants.add(request.user)
        
        serializer = MessageSerializer(message)
        logger.info(f"Message created by {request.user.email} in room {room_id}")
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    except Exception as e:
        logger.error(f"Error creating message: {str(e)}")
        return Response(
            {'error': 'Failed to create message'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def deleteMessage(request, pk):
    """
    Delete a message (message author only)
    """
    try:
        message = Message.objects.get(id=pk)
    except Message.DoesNotExist:
        return Response(
            {'error': 'Message not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.user != message.user:
        logger.warning(f"Unauthorized delete attempt by {request.user.email} on message {pk}")
        return Response(
            {'error': 'You can only delete your own messages'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    try:
        message.delete()
        logger.info(f"Message {pk} deleted by {request.user.email}")
        return Response(
            {'message': 'Message deleted successfully'},
            status=status.HTTP_204_NO_CONTENT
        )
    except Exception as e:
        logger.error(f"Error deleting message {pk}: {str(e)}")
        return Response(
            {'error': 'Failed to delete message'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
