import httpx
from sqlmodel import Session
from database import engine
from models import Driver


def fetch_and_seed_drivers():
    url = "https://api.jolpi.ca/ergast/f1/2024/drivers.json"
    print("Consultando la API de Jolpica...")

    with httpx.Client() as client:
        response = client.get(url)
        response.raise_for_status()
        data = response.json()

    drivers_data = data["MRData"]["DriverTable"]["Drivers"]

    with Session(engine) as session:
        print(f"Se encontraron {len(drivers_data)} pilotos. Guardando en DB...")

        for d in drivers_data:
            driver_number = (
                int(d["permanentNumber"]) if "permanentNumber" in d else None
            )

            new_driver = Driver(
                driver_ref=d["driverId"],
                number=driver_number,
                code=d.get("code"),
                name=d["givenName"],
                last_name=d["familyName"],
                nationality=d["nationality"],
            )

            session.add(new_driver)

        session.commit()
        print("Pilotos guardados correctamente en la base de datos!")


if __name__ == "__main__":
    fetch_and_seed_drivers()
