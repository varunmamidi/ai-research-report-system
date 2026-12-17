import os
import time
from langchain_core.callbacks import BaseCallbackHandler


class TokenTracker(BaseCallbackHandler):
    def __init__(self):
        self.stages, self.calls, self.start = {}, [], time.time()

    def on_chat_model_start(self, serialized, messages, *, run_id, metadata=None, **kwargs):
        self.stages[run_id] = (metadata or {}).get("stage", "unknown")

    def on_llm_end(self, response, *, run_id, **kwargs):
        message = getattr(response.generations[0][0], "message", None)
        usage = getattr(message, "usage_metadata", None) or {}
        self.calls.append((self.stages.pop(run_id, "unknown"),
                           usage.get("input_tokens", 0), usage.get("output_tokens", 0)))

    def summary(self, sources):
        inp, out = sum(c[1] for c in self.calls), sum(c[2] for c in self.calls)
        lines = ["Research Run Summary", f"Sources Processed: {sources}", f"LLM Calls: {len(self.calls)}"]
        lines += [f"  {s}: input {i}, output {o}" for s, i, o in self.calls]
        lines += [f"Input Tokens: {inp}", f"Output Tokens: {out}", f"Total Tokens: {inp + out}",
                  f"Execution Time: {time.time() - self.start:.1f} seconds"]
        pin, pout = os.getenv("INPUT_COST_PER_M"), os.getenv("OUTPUT_COST_PER_M")
        if pin and pout:
            lines.append(f"Estimated Cost: ${(inp * float(pin) + out * float(pout)) / 1e6:.4f}")
        return "\n".join(lines)
