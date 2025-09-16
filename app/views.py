from django.shortcuts import render
from .models import Product
from django.http import JsonResponse ,HttpResponse 
from .serializers import ProductSerializers
import json
import io
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
@csrf_exempt
def pro_list(req):
    
    # all_pro=Product.objects.all()
    # serializer=ProductSerializers(all_pro,many=True)
    # print(serializer)
    # print(serializer.data)
    # print(type(serializer.data))
    # return JsonResponse(serializer.data,safe=False)
    # j_data=json.dumps(serializer.data)
    # return HttpResponse(j_data,content_type='application/json')

    if req.method=='POST':

      content=req.body
      print(content)
      stream = io.BytesIO(content)
      print(stream)
      pdata = JSONParser().parse(stream)
      print(pdata)
      seralizer = ProductSerializers(data=pdata)
      if seralizer.is_valid():
         print(seralizer.validated_data)
         seralizer.save()
         return JsonResponse({'mag':"Data save successfully...."})
      else:
        return JsonResponse(seralizer.errors)

    # if req.method=='POST':
    #     print('Post comes from ve-code')
    #     print(req.body)
    #     data = json.loads(req.body)
    #     print(data)
    #     print(type(data))
    #     Product.objects.create(name=data['name'], price=data['price'],  description=data['description'])
    #     print('data save')
    #     d={'msg':'data saved'}
    #     return JsonResponse(d)
    # else:
        all_pro=Product.objects.all()
        serializer=ProductSerializers(all_pro,many=True)
        j_data=json.dumps(serializer.data)
        return HttpResponse(j_data,content_type='application/json')


                                                                                                      





# def pro_detail(req,pk):
#     all_pro=Product.objects.get(id=pk)
#     serializer=ProductSerializers(all_pro,many=True)
#     j_data=json.dumps(serializer.data)
#     return HttpResponse(j_data,content_type='application/json')


# delete
@csrf_exempt
def pro_detail(req,pk):
    if req.method=='DELETE':
        # id=pk
        # data=Product.objects.get(id=id)
        # data.delete()
        # return JsonResponse({'msg':'object deleted'})
        json_data=req.body
        py_data=json.loads(json_data)
        id=py_data['id']
        print(id)
        data=Product.objects.get(id=id)
        data.delete()
        return JsonResponse({'msg':'object deleted'})
        
    else:
        all_pro=Product.objects.get(id=pk)
        serializer=ProductSerializers(all_pro,many=True)
        j_data=json.dumps(serializer.data)
        return HttpResponse(j_data,content_type='application/json')


# patch
@csrf_exempt
def pro_detail(req,pk):
    if req.method=='PATCH':
        id=pk
        data=Product.objects.get(id=id)
        p_data=json.loads(req.body)
        data.name=p_data['name']
        data.save()
        return JsonResponse({'msg':'data updated'})


# put
@csrf_exempt
def pro_detail(req,pk):
    if req.method=='PUT':
        id=pk
        data=Product.objects.get(id=id)
        p_data=json.loads(req.body)
        data.name=p_data['name']
        data.save()
        return JsonResponse({'msg':'data updated'})