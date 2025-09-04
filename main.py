from repository import PojistenciRepository
from service import PojistenciService
from ui import KonzoloveUI

def main() -> None:
    repo = PojistenciRepository()
    service = PojistenciService(repo)
    ui = KonzoloveUI(service)
    ui.spust()

if __name__ == "__main__":
    main()