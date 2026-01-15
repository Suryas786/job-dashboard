from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count
from .models import Job
from .serializers import JobSerializer

class JobViewSet(ModelViewSet):
    queryset = Job.objects.all().order_by("-created_at")
    serializer_class = JobSerializer

    @action(detail=True, methods=["post"])
    def duplicate(self, request, pk=None):
        job = self.get_object()
        job.pk = None
        job.save()
        return Response(JobSerializer(job).data)

    @action(detail=False, methods=["get"])
    def analytics(self, request):
        return Response({
            "status": Job.objects.values("status").annotate(count=Count("id")),
            "city": Job.objects.values("city").annotate(count=Count("id")),
            "state": Job.objects.values("state").annotate(count=Count("id")),
        })
