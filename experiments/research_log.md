\# Research Log: LLM-Based Python Formal Verification



\## 1. Research Objective



Evaluate the ability of mainstream Large Language Models (ChatGPT, Claude, and Gemini) to generate Python programs with formal contracts that can be verified using Nagini.



The research tasks are:

1\. Find Maximum in an integer array.

2\. Binary Search in a sorted integer array.



\## 2. Environment Setup



| Component | Version / Details |

|---|---|

| Operating System | Windows |

| Python | 3.14.10 |

| Java JDK | Eclipse Temurin 21.0.13 |

| Nagini | 1.3.1 |

| JPype | 1.7.1 |

| Verification Backend | Silicon |

| Virtual Environment | .venv |



\### Setup Steps

\- Created the project directory.

\- Created and activated a Python virtual environment.

\- Updated pip.

\- Installed Nagini and its dependencies.

\- Installed Java JDK 21.

\- Configured JAVA\_HOME and PATH for the current PowerShell session.



\## 3. Initial Verification Test



\### Purpose

Test whether Nagini can successfully verify a simple Python function with preconditions and a postcondition before starting the main experiments.



\### Test Program



```python

from nagini\_contracts.contracts import \*



def add(a: int, b: int) -> int:

&#x20;   Requires(a >= 0)

&#x20;   Requires(b >= 0)

&#x20;   Ensures(Result() == a + b)

&#x20;   return a + b

```



\### Verification Command



```powershell

nagini --verifier silicon test\_nagini.py

```



\### Initial Issue



Nagini initially failed to locate the Java Virtual Machine.



Error:

`JVMNotFoundException: No JVM shared library file (jvm.dll) found.`



\### Resolution



Configured Java environment variables:



```powershell

$env:JAVA\_HOME = "C:\\Program Files\\Eclipse Adoptium\\jdk-21.0.13.10002-hotspot"

$env:Path = "$env:JAVA\_HOME\\bin;$env:Path"

```



Checked the JVM library:



```powershell

Test-Path "$env:JAVA\_HOME\\bin\\server\\jvm.dll"

```



Result: `True`



\### Final Verification Result



```text

Verification successful

Verification took 16.11 seconds.

```



\*\*Conclusion:\*\* The initial test was successfully verified using Nagini with the Silicon backend.



\## 4. Main Experiments



To be completed.



\- ChatGPT: Find Maximum and Binary Search.

\- Claude: Find Maximum and Binary Search.

\- Gemini: Find Maximum and Binary Search.



For each experiment, record:

\- Model name and version.

\- Prompt.

\- Generated source code.

\- Any manual modifications.

\- Nagini verification command.

\- Complete verification output.

\- Verification time.

\- Observed errors and correction attempts.



\## 5. Comparative Evaluation



To be completed after all experiments.



Evaluation criteria:

\- Functional correctness.

\- Contract correctness and completeness.

\- Understandability.

\- Algorithmic efficiency.

\- Formal verification success.



\## 6. Final Conclusions



To be completed after analyzing the experimental results.



\*\*Important:\*\* No experimental result will be reported as successful unless supported by an actual Nagini verification output.

