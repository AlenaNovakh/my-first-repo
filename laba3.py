# Я тут разошлась и решила покреативить, просто в родном городе остался мой корги по кличке Батон :)  Тем более на защиты лаб я уже не успеваю из-за переносов, пусть хоть проверка на ИИ вам будет повеселее
from abc import ABC, abstractmethod

# 1. SINGLETON (Одиночка)
# Управление единым трекером здоровья собаки
class DogHealthTracker:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.energy_points = 1000
            cls._instance.is_happy = True

        return cls._instance

    def spend_energy(self, amount: int):
        self.energy_points -= amount
        print(f"[Dog Tracker] Энергия собаки снижена. Остаток: {self.energy_points} ккал.")

    def get_status(self):
        return f"Энергия: {self.energy_points} ккал, Настроение отличное: {self.is_happy}"


# 2. FACTORY METHOD (Фабричный метод)
# Создание разных видов лакомств для собаки
class DogTreat(ABC):
    calories = 0

    @abstractmethod
    def give_treat(self):
        pass


class MeatTreat(DogTreat):
    calories = 15

    def give_treat(self):
        print(f"Выдано мясное лакомство (калорийность: {self.calories} ккал)")


class BoneTreat(DogTreat):
    calories = 30

    def give_treat(self):
        print(f"Выдана косточка (калорийность: {self.calories} ккал)")


class VeggieTreat(DogTreat):
    calories = 10

    def give_treat(self):
        print(f"Выдано овощное лакомство (калорийность: {self.calories} ккал)")


class TreatDispenser(ABC):
    @abstractmethod
    def create_treat(self) -> DogTreat:
        pass

    def dispense_treat(self):
        treat = self.create_treat()
        treat.give_treat()


class MeatDispenser(TreatDispenser):
    def create_treat(self) -> DogTreat:
        return MeatTreat()


class BoneDispenser(TreatDispenser):
    def create_treat(self) -> DogTreat:
        return BoneTreat()


class VeggieDispenser(TreatDispenser):
    def create_treat(self) -> DogTreat:
        return VeggieTreat()


# 3. ABSTRACT FACTORY (Абстрактная фабрика)
# Создание комплектов амуниции для разных пород собак
class Collar(ABC):
    @abstractmethod
    def put_on(self):
        pass


class Leash(ABC):
    @abstractmethod
    def attach(self):
        pass


class SmallDogCollar(Collar):
    def put_on(self):
        print("Надет легкий ошейник для маленьких пород (с бантиком).")


class SmallDogLeash(Leash):
    def attach(self):
        print("Пристегнут тонкий поводок-рулетка.")


class LargeDogCollar(Collar):
    def put_on(self):
        print("Надет широкий нейлоновый ошейник с металлическими кольцами.")


class LargeDogLeash(Leash):
    def attach(self):
        print("Пристегнут сверхпрочный поводок для тренировок.")


class DogGearFactory(ABC):
    @abstractmethod
    def create_collar(self) -> Collar:
        pass

    @abstractmethod
    def create_leash(self) -> Leash:
        pass


class SmallDogGearFactory(DogGearFactory):
    def create_collar(self) -> Collar:
        return SmallDogCollar()

    def create_leash(self) -> Leash:
        return SmallDogLeash()


class LargeDogGearFactory(DogGearFactory):
    def create_collar(self) -> Collar:
        return LargeDogCollar()

    def create_leash(self) -> Leash:
        return LargeDogLeash()


# 4. BUILDER (Строитель)
# Поэтапная сборка пакета услуг по уходу за собакой (Груминг)
class GroomingPackage:
    def __init__(self):
        self.package_name = ""
        self.services = []

    def add_service(self, service: str):
        self.services.append(service)

    def __str__(self):
        srv = ", ".join(self.services) if self.services else "пустой пакет"
        return f"Пакет услуг '{self.package_name}' [Услуги: {srv}]"


class GroomingBuilder(ABC):
    def __init__(self):
        self.package = GroomingPackage()

    @abstractmethod
    def build_bath(self):
        pass

    @abstractmethod
    def build_haircut(self):
        pass

    @abstractmethod
    def build_nails(self):
        pass

    @abstractmethod
    def build_perfume(self):
        pass

    def get_result(self) -> GroomingPackage:
        return self.package

    def reset(self):
        self.package = GroomingPackage()


class BasicGroomingBuilder(GroomingBuilder):
    def build_bath(self):
        self.package.package_name = "Базовый уход"
        self.package.add_service("Купание с гипоаллергенным шампунем")

    def build_haircut(self):
        self.package.add_service("Гигиеническая стрижка")

    def build_nails(self):
        self.package.add_service("Стрижка когтей")

    def build_perfume(self):
        pass


class LuxuryGroomingBuilder(GroomingBuilder):
    def build_bath(self):
        self.package.package_name = "Люкс-уход"
        self.package.add_service("Купание с массажем и кондиционером")

    def build_haircut(self):
        self.package.add_service("Модельная стрижка по фото")

    def build_nails(self):
        self.package.add_service("Шлифовка когтей и уход за подушечками лап")

    def build_perfume(self):
        self.package.add_service("Нанесение гипоаллергенного парфюма")


class GroomerDirector:
    def __init__(self, builder: GroomingBuilder):
        self.builder = builder

    def assemble_package(self):
        self.builder.reset()
        self.builder.build_bath()
        self.builder.build_haircut()
        self.builder.build_nails()
        self.builder.build_perfume()



# ПРОВЕРКА РАБОТЫ ВСЕХ ПАТТЕРНОВ

if __name__ == "__main__":

    #SINGLETON

    print("\nSINGLETON")

    tracker1 = DogHealthTracker()
    tracker2 = DogHealthTracker()

    print("Трекер 1:", tracker1.get_status())
    print("Трекер 2:", tracker2.get_status())
    print("Один ли это объект:", tracker1 is tracker2)

    tracker1.spend_energy(150)

    print("Состояние через трекер 2:", tracker2.get_status())


    #FACTORY METHOD

    print("\nFACTORY METHOD")

    meat_dispenser = MeatDispenser()
    bone_dispenser = BoneDispenser()
    veggie_dispenser = VeggieDispenser()

    meat_dispenser.dispense_treat()
    bone_dispenser.dispense_treat()
    veggie_dispenser.dispense_treat()


    #ABSTRACT FACTORY

    print("\nABSTRACT FACTORY")

    small_factory = SmallDogGearFactory()

    small_collar = small_factory.create_collar()
    small_leash = small_factory.create_leash()

    print("\nКомплект для маленькой собаки:")
    small_collar.put_on()
    small_leash.attach()

    large_factory = LargeDogGearFactory()

    large_collar = large_factory.create_collar()
    large_leash = large_factory.create_leash()

    print("\nКомплект для крупной собаки:")
    large_collar.put_on()
    large_leash.attach()


    #BUILDER

    print("\nBUILDER")

    basic_builder = BasicGroomingBuilder()
    director = GroomerDirector(basic_builder)

    director.assemble_package()

    basic_package = basic_builder.get_result()

    print("\nБазовый пакет:")
    print(basic_package)

    luxury_builder = LuxuryGroomingBuilder()
    director = GroomerDirector(luxury_builder)

    director.assemble_package()

    luxury_package = luxury_builder.get_result()

    print("\nЛюкс-пакет:")
    print(luxury_package)
