class BaseTool:

    SUPPORTED_ACTIONS = {}

    def execute(self, action, parameters):
        print(f"action============:{action}")
        print(f"parameters============:{parameters}")
        if action not in self.SUPPORTED_ACTIONS:
            raise ValueError(f"Unsupported action: {action}")

        method_name, allowed = self.SUPPORTED_ACTIONS[action]

        method = getattr(self, method_name)

        filtered = {
            k: v
            for k, v in parameters.items()
            if k in allowed
        }

        return method(**filtered)