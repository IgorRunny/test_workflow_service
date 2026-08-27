class SubHandler:
    code = "sub"

    def execute(self, value: float, parameter: float) -> float:
        return value - parameter
