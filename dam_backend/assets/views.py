from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticated
# from rest_framework.authentication import JWTAuthentication
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import Asset
from .serializers import AssetSerializer
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework import filters
from rest_framework_simplejwt.authentication import JWTAuthentication



# class AssetListAPIView(APIView):
#         def get(self, request):
#             assets = Asset.objects.all()
#             k_data = AssetSerializer(assets,many= True)
#             return Response(k_data.data)
#         def post(self,request):
#             d = AssetSerializer(data = request.data)
#             if d.is_valid():
#                 return Response(d.data, status=status.HTTP_201_CREATED)
            # return Response(d.errors, status=status.HTTP_400_BAD_REQUEST)


class AssetViewSet(ModelViewSet):
    queryset = Asset.objects.all()
    serializer_class = AssetSerializer

    # FILTER
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['asset_type', 'status']

    # SEARCH (contains)
    search_fields = ['name', 'serial_number']

    # ORDER
    ordering_fields = ['created_at', 'name']
    ordering = ['-created_at'] 
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        return [IsAdminUser()]
    
# class UpdateAsset(APIView):

#     def put(self, request, pk):
#         asset = Asset.objects.get(id=pk)
#         serializer = AssetSerializer(asset, data=request.data)

#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)

#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
# class DeleteAsset(APIView):

#     def delete(self, request, pk):
#         asset = Asset.objects.get(id=pk)
#         asset.delete()
#         return Response(
#             {"message": "Asset deleted successfully"},
#             status=status.HTTP_204_NO_CONTENT
#         )


            