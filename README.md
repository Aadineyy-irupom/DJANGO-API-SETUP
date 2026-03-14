# 🚀 Django REST Framework Architecture Demo

### APIView → GenericAPIView → Mixins → ViewSets → Routers

This project demonstrates **how Django REST Framework (DRF) evolves from low-level control to full automation**.

Instead of learning DRF concepts separately, this project shows **all architectures in one place using the same Student API**.

---

# 📚 Learning Objectives

By exploring this project you will understand:

✅ What **REST APIs** are
✅ How **Django REST Framework works internally**
✅ The difference between

* APIView
* GenericAPIView
* Mixins
* ViewSets
* Routers

✅ Why industry mostly uses **ViewSets + Routers**

---

# 🧠 DRF Architecture Evolution

DRF provides layers of abstraction to reduce boilerplate code.

```
APIView
   ↓
GenericAPIView
   ↓
Mixins
   ↓
ViewSets
   ↓
Routers
```

Each layer **adds automation and removes repetitive code**.

---

# 🏗 Project Structure

```
drf_architecture_demo
│
├── manage.py
│
├── drf_architecture_demo
│   ├── settings.py
│   ├── urls.py
│
├── apiview_app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── generic_app
│
├── mixin_app
│
└── viewset_app
```

Each app demonstrates **a different DRF approach**.

| App         | DRF Concept        |
| ----------- | ------------------ |
| apiview_app | APIView            |
| generic_app | GenericAPIView     |
| mixin_app   | Mixins             |
| viewset_app | ViewSets + Routers |

---

# 🧩 Core Model

All APIs work with a **Student model**.

📄 `models.py`

```python
from django.db import models

class Student(models.Model):

    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)

    def __str__(self):
        return self.name
```

Database table fields:

| Field  | Type         |
| ------ | ------------ |
| id     | AutoField    |
| name   | CharField    |
| age    | IntegerField |
| course | CharField    |

Example record:

```
ID   Name      Age   Course
1    Alice     21    AI
```

---

# 🔄 Serializer

A **serializer converts model objects to JSON and vice versa**.

📄 `serializers.py`

```python
from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student
        fields = '__all__'
```

### Why Serializer?

It performs:

✔ Validation
✔ Data conversion
✔ Object creation

Example output:

```json
{
 "id": 1,
 "name": "Alice",
 "age": 21,
 "course": "AI"
}
```

---

# 🔹 APIView

## Concept

`APIView` is the **lowest level DRF class-based API view**.

You must manually handle everything.

---

## Responsibilities

You write:

* GET logic
* POST logic
* Querysets
* Serialization
* Responses

---

## Example

📄 `apiview_app/views.py`

```python
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Student
from .serializers import StudentSerializer


class StudentAPIView(APIView):

    def get(self, request):

        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

        return Response(serializer.data)
```

---

## Request Flow

```
Client
   ↓
APIView
   ↓
Query Database
   ↓
Serializer
   ↓
Response(JSON)
```

---

## Pros

✔ Full control
✔ Easy to understand

## Cons

❌ Repetitive code
❌ Manual CRUD implementation

---

# 🔹 GenericAPIView

## Concept

`GenericAPIView` extends APIView and provides **helper attributes and methods**.

---

## Helper Features

| Feature          | Purpose             |
| ---------------- | ------------------- |
| queryset         | defines data source |
| serializer_class | defines serializer  |
| get_queryset()   | fetch objects       |
| get_serializer() | serializer instance |
| get_object()     | fetch single object |

---

## Example

📄 `generic_app/views.py`

```python
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response

from .models import Student
from .serializers import StudentSerializer


class StudentGenericAPIView(GenericAPIView):

    queryset = Student.objects.all()
    serializer_class = StudentSerializer


    def get(self, request):

        students = self.get_queryset()
        serializer = self.get_serializer(students, many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

        return Response(serializer.data)
```

---

## Advantages

✔ Cleaner code
✔ Built-in helpers

## Still Required

You must still define:

```
get()
post()
put()
delete()
```

---

# 🔹 Mixins

## Concept

Mixins provide **prebuilt CRUD logic**.

Instead of writing logic manually, DRF provides reusable components.

---

## Common Mixins

| Mixin              | Operation |
| ------------------ | --------- |
| ListModelMixin     | GET all   |
| CreateModelMixin   | POST      |
| RetrieveModelMixin | GET one   |
| UpdateModelMixin   | PUT       |
| DestroyModelMixin  | DELETE    |

---

## Example

📄 `mixin_app/views.py`

```python
from rest_framework import mixins
from rest_framework.generics import GenericAPIView

from .models import Student
from .serializers import StudentSerializer


class StudentMixinView(
        mixins.ListModelMixin,
        mixins.CreateModelMixin,
        GenericAPIView):

    queryset = Student.objects.all()
    serializer_class = StudentSerializer


    def get(self, request):
        return self.list(request)


    def post(self, request):
        return self.create(request)
```

---

## Advantages

✔ Reusable CRUD logic
✔ Much less code

---

# 🔹 ViewSets

## Concept

ViewSets combine:

```
GenericAPIView + Mixins
```

and automatically create CRUD endpoints.

---

## Example

📄 `viewset_app/views.py`

```python
from rest_framework.viewsets import ModelViewSet
from .models import Student
from .serializers import StudentSerializer


class StudentViewSet(ModelViewSet):

    queryset = Student.objects.all()
    serializer_class = StudentSerializer
```

---

## Automatic CRUD

| Method  | Action         |
| ------- | -------------- |
| GET     | list           |
| POST    | create         |
| GET /id | retrieve       |
| PUT     | update         |
| PATCH   | partial update |
| DELETE  | destroy        |

---

## Advantages

✔ Extremely concise
✔ Industry standard
✔ Automatically supports full CRUD

---

# 🔹 Routers

## Concept

Routers automatically generate URL patterns for ViewSets.

Without routers you must manually create URLs.

---

## Router Example

📄 `viewset_app/urls.py`

```python
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet

router = DefaultRouter()
router.register('students', StudentViewSet)

urlpatterns = router.urls
```

---

## Automatically Generated Endpoints

```
GET     /students/
POST    /students/
GET     /students/{id}/
PUT     /students/{id}/
PATCH   /students/{id}/
DELETE  /students/{id}/
```

---

# 🌐 API Endpoints

| Architecture   | Endpoint                |
| -------------- | ----------------------- |
| APIView        | /api/apiview/students/  |
| GenericAPIView | /api/generic/students/  |
| Mixins         | /api/mixins/students/   |
| ViewSets       | /api/viewsets/students/ |

---

# 🧪 Testing with HTTPie

## Get students

```
http GET http://127.0.0.1:8000/api/viewsets/students/
```

---

## Create student

```
http POST http://127.0.0.1:8000/api/viewsets/students/ \
name="Alice" \
age:=21 \
course="AI"
```

---

## Update student

```
http PUT http://127.0.0.1:8000/api/viewsets/students/1/ \
name="Alice Updated" \
age:=22 \
course="ML"
```

---

## Delete student

```
http DELETE http://127.0.0.1:8000/api/viewsets/students/1/
```

---

# 📊 DRF Comparison Table

| Feature        | APIView | GenericAPIView | Mixins    | ViewSets    | Routers        |
| -------------- | ------- | -------------- | --------- | ----------- | -------------- |
| Automation     | ❌       | ⚠              | ✔         | ✔✔          | ✔✔✔            |
| Code Size      | Large   | Medium         | Small     | Very Small  | Minimal        |
| CRUD Support   | Manual  | Manual         | Partial   | Automatic   | Automatic URLs |
| Industry Usage | Rare    | Sometimes      | Sometimes | Very Common | Very Common    |

---

# 🧑‍💻 Code Complexity Comparison

```
APIView        → ~40 lines
GenericAPIView → ~30 lines
Mixins         → ~20 lines
ViewSets       → ~8 lines
Routers        → ~2 lines
```

This demonstrates **how DRF progressively reduces boilerplate code**.

---

# 🎓 Key Takeaway

DRF allows you to choose the **level of abstraction** you need.

| Use Case          | Recommended    |
| ----------------- | -------------- |
| Custom API logic  | APIView        |
| Medium complexity | GenericAPIView |
| Reusable CRUD     | Mixins         |
| Standard REST API | ViewSets       |
| Automatic routing | Routers        |

---

# ⭐ Industry Best Practice

Most production DRF applications use:

```
ModelViewSet + Routers
```

because it provides:

✔ Clean architecture
✔ Minimal code
✔ Standard REST endpoints
✔ Easy scalability

---

# 🚀 Conclusion

This project demonstrates how DRF evolves from **manual API creation to fully automated REST APIs**.

Understanding these layers helps developers:

* write cleaner APIs
* reduce code duplication
* follow industry best practices

---

**Happy Learning Django REST Framework! 🐍🚀**
