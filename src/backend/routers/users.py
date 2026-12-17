from fastapi import APIRouter,Depends
from fastapi import FastAPI

app = FastAPI()

router = APIRouter()

@router.get("/users")
def get_users():
    return {"messsage":"getting users"}

@router.post("/users")
def create_users():
    return {"message":"creating users"}

#prefix in api
router = APIRouter(prefix="/users")

@router.get("/")
def get_router():
    return {"message":"getting all users"}

@router.get("/{user_id}")
def get_details(user_id:int):
    return{"message":"user details"}

#Tags in fastapi

router = APIRouter(prefix="/products",tags=["Products"])

@router.get("/")
def get_products():
    return {"message": "All products"}

@router.get("/{product_id}")
def get_product(product_id: int):
    return {"product_id": product_id}

#Dependency injection

def verify_token():
    return "Token verified"

router = APIRouter(prefix="/users",tags=["Users"],dependencies=[Depends(verify_token)])

@router.get("/")
def get_user():
    return {"messages":"getting users"}


#dependency with parameters
def get_product(product_id:int):
    return {
        "product_id":product_id,
        "product_name":"belt"
    }

@router.get("/products/{product_id}")
def details(product = Depends(get_product)):
    return product

#sub dependency
def get_product_id():
    return 5

def get_product(id:int = Depends(get_product_id)):
    return{
        "product_id":id,
        "product_name":"laptop"
    }

@router.get("/product")
def get_product(product = Depends(get_product)):
    return product

#class based dependency
class UserFilter():
    def __init__(self,name:int,city:str):
        self.name = name
        self.city = city

@router.get("/users")
def details(users:UserFilter= Depends(UserFilter)):
    return {
        "name":users.name,
        "city":users.city
    }

# yield dependency
def get_connection():
    print("collection opened")

    try:
        yield("database connected")
    finally:
        print("connection closed")        

@router.get("/database")
def value(collection = Depends(get_connection)):
    return collection        

#dependency override and testing
def get_user():
    return {"name":"real User"}    

def fake_user():
    return{"name":"fake user"}

app.dependency_overrides[get_user] = fake_user

@router.get("/user")
def user_details(user= Depends(get_user)):
    return user

#for global we can write like
def verify_token():
    print("Verifying token")

app = FastAPI(dependencies=[Depends(verify_token)])

#use cache
