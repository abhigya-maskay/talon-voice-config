from talon import Context

# Import the original symbol_key_dict and create a modified copy
from user.community.core.keys.symbols import symbol_key_dict

# Create a new dict without "dot" and "bang"
custom_symbol_key_dict = {k: v for k, v in symbol_key_dict.items() if k not in ("dot", "bang")}

# Override the Talon list with our custom version
ctx = Context()
ctx.lists["user.symbol_key"] = custom_symbol_key_dict
