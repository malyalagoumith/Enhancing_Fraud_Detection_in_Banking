from django.db import models


class ClientRegister_Model(models.Model):
    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=50)
    password = models.CharField(max_length=20)
    phoneno = models.CharField(max_length=15)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)
    address = models.TextField()   # changed
    gender = models.CharField(max_length=10)


class detect_fraud_in_banking(models.Model):

    CID = models.CharField(max_length=50)
    CName = models.CharField(max_length=100)
    Gen = models.CharField(max_length=10)
    Age = models.IntegerField()   # changed (better practice)
    State = models.CharField(max_length=50)
    City = models.CharField(max_length=50)
    BB = models.CharField(max_length=50)
    AT = models.CharField(max_length=50)
    TID = models.CharField(max_length=50)
    TDate = models.DateField()   # better type
    TTime = models.TimeField()   # better type
    TAmount = models.FloatField()  # better type
    MID = models.CharField(max_length=50)
    TType = models.CharField(max_length=50)
    MCat = models.CharField(max_length=50)
    ABal = models.FloatField()   # better type
    TDevice = models.CharField(max_length=50)
    TLoc = models.CharField(max_length=100)
    TCur = models.CharField(max_length=20)
    TDesc = models.TextField()   # changed
    Prediction = models.CharField(max_length=20)


class detection_accuracy(models.Model):
    names = models.CharField(max_length=100)
    ratio = models.CharField(max_length=100)


class detection_ratio(models.Model):
    names = models.CharField(max_length=100)
    ratio = models.CharField(max_length=100)