from rest_framework import viewsets, mixins, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from .models import Job, Application
from .serializers import JobSerializer, ApplicationSerializer
from .permissions import IsRecruiter, IsCandidate, IsJobOwnerRecruiter

class JobViewSet(mixins.ListModelMixin,
                 mixins.CreateModelMixin,
                 viewsets.GenericViewSet):
    queryset = Job.objects.all().order_by("-created_at")
    serializer_class = JobSerializer

    def get_permissions(self):
        if self.action in ["create"]:
            return [IsRecruiter()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=["post"], permission_classes=[IsCandidate])
    def apply(self, request, pk=None):
        job = self.get_object()
        app, created = Application.objects.get_or_create(job=job, candidate=request.user)
        serializer = ApplicationSerializer(app)
        status_code = status.HTTP_201_CREATED if created else status.HTTP_200_OK
        return Response(serializer.data, status=status_code)

class JobApplicantsView(APIView):
    def get(self, request, pk):
        job = get_object_or_404(Job, pk=pk)
        perm = IsJobOwnerRecruiter()
        if not perm.has_object_permission(request, self, job):
            return Response({"detail": "Not authorized."}, status=403)
        apps = job.applications.select_related("candidate").all().order_by("-created_at")
        data = ApplicationSerializer(apps, many=True).data
        return Response(data)
