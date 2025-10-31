from django.db import transaction
from django.http import HttpRequest
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.conf import settings

from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status

from datetime import datetime, timedelta
from io import BytesIO

from project.models import *
from project.functions import *
from project.mixins import *

from .serializers import FileSerializer
from .api import *


# Create your views here.


class UploadFileAPI(LoginRequiredApiMixin, generics.GenericAPIView):
    serializer_class = FileSerializer
    parser_classes = (MultiPartParser, FormParser)

    
    def post(self, request, *args, **kwargs):
        try:
            with transaction.atomic():
                conversion_api = request.data.get("conversion_api")
                if conversion_api is not None:
                    request.data.pop("conversion_api", None)

                    new_request = HttpRequest()
                    new_request.method = "POST"
                    new_request.FILES["mht_file"] = request.FILES.get("file")
                    new_request.user = Account.objects.get(username = Developer_Username)
                    response = globals()[conversion_api](new_request)
                    
                    # Check if the response is a FileResponse
                    if isinstance(response, FileResponse):
                        byte_content = response.getvalue()
                        original_full_filename = response["Content-Disposition"].split("filename=")[1].strip('"')
                        request.data["file"] = InMemoryUploadedFile(
                            BytesIO(byte_content),      # Content
                            None,                       # Field name (irrelevant)
                            original_full_filename,     # Use the original full filename
                            response["Content-Type"],   # Content type
                            len(byte_content),          # Size
                            None                        # Charset (irrelevant for binary files)
                        )
                        request.data["filetype"] = original_full_filename.split('.')[-1]
                        # print("File is converted successfully")

                    else:
                        response_content = json.loads(response.content.decode("utf-8"))
                        success = response_content["success"]
                        if success == True:
                            pass
                            # print("Unknown")
                        else:
                            # print("File fails to be converted")
                            message = response_content["message"]
                            detail = response_content["detail"]
                            detail = f"{message}: {detail}"
                            raise Exception(detail)
                    

                # print(request.data)
                content_date = request.data.get("content_date", None)
                if content_date != None:
                    request.data["content_date"] = read_datetime(content_date)
                request.data["filename"] = request.data["file"].name.rsplit('.', 1)[0] if request.data.get("filename") is None else request.data.get("filename")
                request.data["timestamp"] = datetime.now()
                serializer = self.get_serializer(data=request.data)
                serializer.is_valid(raise_exception=True)
                # print(serializer)
                project = Project.objects.get(projectID = request.data["projectID"])
                serializer.validated_data["project"] = project
                instance = serializer.save()
                response = Response()
                data = {"pk": instance.pk, "fields": {"project": project.projectID}}
                data["fields"].update(serializer.data)

                data["fields"]["file"] = instance.file.url
                if data["fields"]["file"].startswith(settings.MEDIA_URL):
                    data["fields"]["file"] = data["fields"]["file"][len(settings.MEDIA_URL):]

                response.data = {
                    "success": True,
                    "message": "Success in uploading file",
                    "data": data
                }
                response.status = status.HTTP_201_CREATED
                return response

        except Exception as e:
            return Response({"success": False, "message": "Error in uploading file", "detail": str(e)})
        
