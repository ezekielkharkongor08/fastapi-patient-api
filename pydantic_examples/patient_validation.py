from pydantic import BaseModel, EmailStr,AnyUrl, Field, field_validator, computed_field, model_validator
# Field is use for data validation and metadata
from typing import List, Dict, Optional, Annotated
# The Annotated is to attach context-specific metadata to type hints, enabling data validation, documentation, and extra constraints without changing the actual runtime type behavior.

class Patient(BaseModel):
    
    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 words', examples=['Eza', 'Eze'])]
    
    email: EmailStr         # here EmailStr is used for data validation for email
     
    linkedin_url: AnyUrl    # here AnyUrl is used for data validation for url's
    
    age: int = Field(gt=0, lt=80)   # Here Field(gt=0, lt=80) is saying age should be >= 0 or <= 80
    
    weight: float = Field(gt=0) # Here Field(gt=0) is saying that weight should always be > 0          
    married: Annotated[bool, Field(default=None, description='Is the patient married or not')]
    
    allertgies: Optional[List[str]] = None  # The default valus is None
    contact_details: Dict[str, str]         # Both Key and string are str
    
    
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        
        vaild_domians = ['hdfc.com', 'icici.com']
        # abc@gmail.com
        domain_name = value.split('@')[-1]
        
        if domain_name not in vaild_domians:
            raise ValueError('Not in vaild domain')
      
    @field_validator('email')
    @classmethod  
    def transform_name(cls, value):
        return value.upper()
    
    
    @field_validator('age', mode='before')  # mode are of two types before and after  
    # mode='before' runs before any type conversion
    # mode='after' runs after any type conversion -> this is the default
    
    @classmethod  
    def validate(cls, value):
            if 0 < value < 100:
                return value
            else:
                raise ValueError('Age should be in between 0 and 100')
            
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patient older than 60 must have an emergency contact')
        return model
                
                
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = (self.weight / (self.height**2), 2)
        
        return bmi
                          
                
def insert_patient_data(patient: Patient):
        
    print(patient.name)
    print(patient.age)
    print('Updated')
        

def update_patient_data(patient: Patient):
        
    print(patient.name)
    print(patient.age)
    print('Updated')
    
patient_info ={'name': 'Eza', 'age': '20' , 'email': 'abs@gmail.com', 'linkedin_url':'http://linked.com/1532', 'weight': 65, 'married': False, 'allergies': ['pollen', 'dust'], 'contact_details': {'phone': '4546486'}}

patient1 = Patient(**patient_info) # the ** is used to inipacked the dict

update_patient_data(patient1)