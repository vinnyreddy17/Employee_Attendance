from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth import authenticate
from django.utils import timezone
from .models import Attendance, Employee
from .serializers import AttendanceSerializer

#  Employee Login
@api_view(['POST'])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = Employee.objects.get(username=username,password=password)

    if user:
        return Response({"message": "Login successful", "user_id": user.id})
    return Response({"error": "Invalid credentials"}, status=400)


#  Punch In
@api_view(['POST'])
def punch_in(request):
    user_id = request.data.get('user_id')

    try:
        employee = Employee.objects.get(id=user_id)
    except Employee.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    # Prevent multiple punch-ins
    if Attendance.objects.filter(employee=employee, punch_out_time__isnull=True).exists():
        return Response({"error": "Already punched in!"}, status=400)

    attendance = Attendance.objects.create(
        employee=employee,
        punch_in_time=timezone.now()
    )

    return Response({"message": "Punched in successfully"})


#  Punch Out
@api_view(['POST'])
def punch_out(request):
    user_id = request.data.get('user_id')

    try:
        employee = Employee.objects.get(id=user_id)
    except Employee.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    try:
        attendance = Attendance.objects.get(
            employee=employee,
            punch_out_time__isnull=True
        )
    except Attendance.DoesNotExist:
        return Response({"error": "No active punch-in found"}, status=400)

    attendance.punch_out_time = timezone.now()
    attendance.save()

    return Response({
        "message": "Punched out successfully",
        "work_duration": attendance.work_duration
    })


#  Attendance Report
@api_view(['GET'])
def attendance_report(request, user_id):
    try:
        employee = Employee.objects.get(id=user_id)
    except Employee.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    records = Attendance.objects.filter(employee=employee)
    serializer = AttendanceSerializer(records, many=True)

    return Response(serializer.data)

