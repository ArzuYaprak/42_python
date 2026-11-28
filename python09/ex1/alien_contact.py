from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from enum import Enum#izin verilen seçenekleri isimlendirip bir arada tuttuğumuz yapı

class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"
    
class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False
    
    @model_validator(mode="after")
    def check_contact_rules(self) -> "AlienContact":#tırnsk içerisinde yazılmasının sebebi AlienContact sınıfını tanımlamayı henüz bitirmeden onun adını kullanıyoruz:
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with AC")
        
        if self.contact_type == ContactType.PHYSICAL:
            if not self.is_verified:
                raise ValueError(
                    "Physical contact reports must be verified"
                )
        if self.contact_type == ContactType.TELEPATHIC:
            if self.witness_count < 3:
                raise ValueError(
                    "Telepathic contact requires at least 3 witnesses"
                )
        if self.signal_strength > 7.0:
            if not self.message_received:
                raise ValueError(
                    "Strong signals must include received messages"
                )
        return self#Buradaki "AlienContact" bir metin döndüreceğimiz anlamına gelmez. Metot yine self, yani AlienContact nesnesi döndürür:
    
def main() -> None:
    print("Alien Contact Log Validation")
    print("=" * 38)

    try:
        contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime(2024, 1, 15, 22, 0),
            location="Area 51, Nevada",
            contact_type=ContactType.RADIO,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="Greetings from Zeta Reticuli",
        )

        print("Valid contact report:")
        print(f"ID: {contact.contact_id}")
        print(f"Type: {contact.contact_type.value}")
        print(f"Location: {contact.location}")
        print(f"Signal: {contact.signal_strength}/10")
        print(f"Duration: {contact.duration_minutes} minutes")
        print(f"Witnesses: {contact.witness_count}")
        print(f"Message: '{contact.message_received}'")

    except ValidationError as error:
        print(error)
        
    print("=" * 38)

    try:
        AlienContact(
            contact_id="AC_2024_002",
            timestamp=datetime(2024, 1, 15, 23, 0),
            location="Area 51, Nevada",
            contact_type=ContactType.TELEPATHIC,
            signal_strength=5.0,
            duration_minutes=10,
            witness_count=2,
        )
    except ValidationError as error:
        print("Expected validation error:")
        for detail in error.errors():
            message = detail["msg"]
            print(message.removeprefix("Value error, "))
            
if __name__ == "__main__":
    main()