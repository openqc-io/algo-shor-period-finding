"""Auto-generated template for shor-period-finding.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// Shor's period finding: f(x) = 7^x mod 15, period r=4\n// ev[0..3]: evaluation register, tg[0..3]: target register\nqreg ev[4];\nqreg tg[4];\ncreg c[4];\n// Superpose evaluation register\nh ev[0]; h ev[1]; h ev[2]; h ev[3];\n// Initialize target to |1> (= |0001> in binary with tg[0]=LSB)\nx tg[0];\n// Controlled modular multiplications: 7^(2^k) mod 15\n// 7^1 mod 15 = 7 = |0111>: controlled from ev[3] (LSB of evaluation)\ncx ev[3],tg[0]; cx ev[3],tg[1]; cx ev[3],tg[2];\n// 7^2 mod 15 = 4 = |0100>: controlled from ev[2]\ncx ev[2],tg[2];\n// 7^4 mod 15 = 1 (identity): controlled from ev[1] \u2014 no gates needed\n// 7^8 mod 15 = 1 (identity): controlled from ev[0] \u2014 no gates needed\n// Inverse QFT on evaluation register\nswap ev[0],ev[3];\nswap ev[1],ev[2];\nh ev[0];\ncu1(-1.5707963267948966) ev[1],ev[0];\nh ev[1];\ncu1(-0.7853981633974483) ev[2],ev[0];\ncu1(-1.5707963267948966) ev[2],ev[1];\nh ev[2];\ncu1(-0.3926990816987242) ev[3],ev[0];\ncu1(-0.7853981633974483) ev[3],ev[1];\ncu1(-1.5707963267948966) ev[3],ev[2];\nh ev[3];\nmeasure ev[0] -> c[0];\nmeasure ev[1] -> c[1];\nmeasure ev[2] -> c[2];\nmeasure ev[3] -> c[3];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
