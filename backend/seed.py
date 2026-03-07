import httpx
from sqlmodel import Session, select
from database import engine
from models import Drivers, Circuits, Constructors, Races


def fetch_and_seed_drivers():
    url = "https://api.jolpi.ca/ergast/f1/2026/drivers.json"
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

            new_driver = Drivers(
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


def fetch_and_seed_circuits():
    url = "https://api.jolpi.ca/ergast/f1/circuits.json"
    print("Consultando API de Circuitos...")

    with httpx.Client() as client:
        response = client.get(url)
        response.raise_for_status()
        data = response.json()

    circuit_data = data["MRData"]["CircuitTable"]["Circuits"]

    with Session(engine) as session:
        print(f"Se encontraron {len(circuit_data)} circuitos. Guardando en DB...")

        for d in circuit_data:
            new_circuit = Circuits(
                circuit_ref=d["circuitId"],
                name=d["circuitName"],
                url=d["url"],
                locality=d["Location"]["locality"],
                country=d["Location"]["country"],
            )
            session.add(new_circuit)
        session.commit()
        print("¡Circuitos guardados correctamente!")


def fetch_and_seed_constructors():
    url = "https://api.jolpi.ca/ergast/f1/2026/constructors.json"
    print("Consultando API de constructores")

    with httpx.Client() as client:
        response = client.get(url)
        response.raise_for_status()
        data = response.json()

    constructor_data = data["MRData"]["ConstructorTable"]["Constructors"]

    with Session(engine) as session:
        print(
            f"Se encontraron {len(constructor_data)} constructores. Guardando en DB..."
        )

        for d in constructor_data:
            new_constructor = Constructors(
                constructor_ref=d["constructorId"],
                name=d["name"],
                nationality=d["nationality"],
                url=d["url"],
            )
            session.add(new_constructor)
        session.commit()
        print("Constructores guardados correctamente!")


def fetch_and_seed_race():
    url = "https://api.jolpi.ca/ergast/f1/2026/races.json"
    print("COnsultando API de carreras")

    with httpx.Client() as client:
        response = client.get(url)
        response.raise_for_status()
        data = response.json()

    race_data = data["MRData"]["RaceTable"]["Races"]

    with Session(engine) as session:
        print(f"Se encontraron {len(race_data)} carreras. Guardando en DB...")

        for r in race_data:
            api_circuit_ref = r["Circuit"]["circuitId"]
            statement = select(Circuits).where(Circuits.circuit_ref == api_circuit_ref)
            circuit_db = session.exec(statement).first()

            if circuit_db:
                new_race = Races(
                    season=int(r["season"]),
                    round=int(r["round"]),
                    name=r["raceName"],
                    date=r["date"],
                    circuit_id=circuit_db.id,
                )
                session.add(new_race)
            else:
                print(f"Aviso: No se encontró el circuito {api_circuit_ref} en la DB")
        session.commit()
        print("Carreras guardadas correctamente")


if __name__ == "__main__":
    fetch_and_seed_drivers()
    fetch_and_seed_circuits()
    fetch_and_seed_constructors()
    fetch_and_seed_race()
