from neo4j import GraphDatabase

class Neo4JSingleton:
    _instance = None
    _driver = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Neo4JSingleton, cls).__new__(cls)
        return cls._instance

    def initialize_client(self, uri: str, database: str, username: str, password: str):
        if self._driver is not None:
            try:
                self._driver.close()
            except:
                pass
        self._driver = GraphDatabase.driver(uri=uri, auth=(username, password))
        return True

    def get_driver(self):
        if not self._driver:
            raise Exception("Neo4j driver chưa được khởi tạo!")
        return self._driver

    def close(self):
        if self._driver:
            try:
                self._driver.close()
            finally:
                self._driver = None
