# AI accelerator architecture: course syllabus

Status: draft, under construction
Institution: Technion
Academic year: 2027
Last updated: 2026-12-15

---

## 1. Course overview

This is an advanced computer architecture course for electrical and computer engineering students.
It starts where the standard architecture sequence ends. Students arrive knowing how a single core
works and how the design moved from one core to multicore and then to manycore processors. This
course takes the next step and studies the hardware that sits beside the processor to run AI
workloads: GPUs, tensor units and dedicated neural network accelerators.

The course follows one thread for the whole semester. Each student team builds a small, standalone
AI accelerator on an FPGA, the Terasic DE10-Lite board, and runs real AI workloads on it as test
cases: a quantized convolutional network (CNN) for image classification and a small language model
trained on the TinyStories dataset. The lectures supply the theory that each stage of the build
needs, and the lab sessions turn it into working Verilog on the board.

The central question of the course is where the bottleneck is. For each workload we ask whether it
is limited by compute, by memory bandwidth or by memory capacity, and we measure the answer on our
own hardware rather than taking it from a datasheet. A CNN and a transformer stress an accelerator
in different ways, and the course is built so that students see this difference in their own
measurements. Along the way we cover quantization, the memory wall, dataflow and tiling, how work is
spread across processing elements, and the system-level decisions that shape an accelerator: what
stays on chip, what streams from external memory, and how the host controls the device.

The FPGA is a deliberate constraint. The DE10-Lite has a modest number of hardware multipliers, a
small amount of on-chip memory and a single 16-bit SDRAM interface. These limits are close to the
limits that shape commercial accelerators, only smaller, and they force the same design decisions.

The semester ends with a competition. The lecturer publishes a fixed TinyStories transformer, with
its size, number format, weights and test prompts fully specified, together with the lecturer's own
reference implementation on the same board. Each team implements the same model on its accelerator
and tries to beat the reference in measured performance, while producing exactly the specified
output.

| Field | Value |
|---|---|
| Course name | AI accelerator architecture |
| Course number | TBD |
| Semester | TBD |
| Credit points | TBD |
| Language | TBD |
| Format | Lecture and FPGA lab, team project |
| Weekly hours | TBD |

---

## 2. Instructor and staff

| Role | Name | Contact | Office hours |
|---|---|---|---|
| Lecturer | TBD | TBD | TBD |
| TA | TBD | TBD | TBD |

---

## 3. Learning objectives

By the end of this course, participants will be able to:

1. Describe an AI workload in architectural terms: operation count, data movement, arithmetic
   intensity and memory footprint, layer by layer.
2. Use the roofline model to predict whether a given layer on a given device is bound by compute or
   by memory bandwidth, and confirm the prediction by measurement.
3. Choose a number format for a model, quantize it, and quantify the effect on accuracy and on
   hardware cost.
4. Design and verify in Verilog a matrix multiplication engine based on a systolic array, together
   with the on-chip buffering and tiling it needs.
5. Map a CNN and a small transformer onto that engine, run them on the FPGA and check the results
   bit-exactly against a software reference model.
6. Explain how GPUs and dedicated accelerators organize compute and memory, and how work is
   distributed across many processing elements and many chips.
7. Identify the bottleneck of a running accelerator, propose an architectural change, and show its
   effect with measured numbers, under a fixed specification and against a measured reference.

---

## 4. Prerequisites

Required: Digital systems (course number TBD). Laboratory 1A, digital design in Verilog (course
number TBD).

Recommended: Computer organization or computer architecture (course number TBD).

Participants are expected to write and simulate synthesizable Verilog, to read a timing report, and
to understand pipelines, caches and the basic multicore model. Working knowledge of Python is needed
for the reference models.

Tooling and equipment: a Terasic DE10-Lite board (Intel MAX 10, 10M50 device) per team, Intel
Quartus Prime Lite, a Verilog simulator such as ModelSim or Questa Intel FPGA Edition, Python with
PyTorch for the reference models, and a personal laptop for the whole semester.

---

## 5. Course structure

The semester is built around a single accelerator that grows from week to week. Weeks 1 to 4 build
the analytical tools: workload characterization, the roofline model and quantization, all checked
against Python reference models. Weeks 5 to 8 build the compute core and its memory system, and end
with a quantized CNN running on the board. Weeks 9 to 11 add host control and the units a
transformer needs, and end with TinyStories text generation on the board. Week 12 widens the view to
GPUs, commercial accelerators and distribution across many devices, and opens the final competition.
Week 13 is the competition itself.

Each week has a lecture followed by a lab session on the board. Work is done in teams of two. There
are two project milestones, the CNN at week 8 and TinyStories at week 11, followed by the final
competition, in which every team implements the same specified transformer and competes against the
lecturer's reference implementation.

---

## 6. Weekly schedule

| Week | Topic | Training or lab | Video | Materials | Assignment |
|---|---|---|---|---|---|
| 1 | Beyond the manycore: why accelerators | Board bring-up, host link, resource inventory | TBD | TBD | L1 |
| 2 | AI workloads as an architect sees them | Python reference models, operation and byte counts | TBD | TBD | L2 |
| 3 | The roofline model and the memory wall | Measuring SDRAM bandwidth, drawing the board's roofline | TBD | TBD | L3 |
| 4 | Number formats and quantization | Quantizing the CNN to INT8, bit-exact reference | TBD | TBD | L4 |
| 5 | The MAC array and systolic dataflow | Systolic array in Verilog, testbench against reference | TBD | TBD | L5 |
| 6 | Memory hierarchy for accelerators | Tiled GEMM with double-buffered on-chip memory | TBD | TBD | L6 |
| 7 | Mapping convolution | Convolution layers on the GEMM engine | TBD | TBD | L7 |
| 8 | CNN on the board | Full CNN inference, accuracy and throughput | TBD | TBD | Milestone 1 |
| 9 | The host and the accelerator | Soft-core controller and command stream | TBD | TBD | L8 |
| 10 | The transformer in hardware | Matrix-vector unit, softmax, normalization, KV cache | TBD | TBD | L9 |
| 11 | TinyStories end to end | Text generation on the board, tokens per second | TBD | TBD | Milestone 2 |
| 12 | GPUs, commercial accelerators and scale-out | Competition specification published, performance model | TBD | TBD | Competition plan |
| 13 | The final competition | Measured runs on the board, presentations | TBD | TBD | Competition entry |

---

## 7. Modules in detail

### Lecture 1: Beyond the manycore, why accelerators

The first lecture connects the course to the architecture sequence the students have completed. We
review briefly the path from the single core to multicore and manycore designs, and the forces
behind it: the end of frequency scaling, the power wall and the limits of instruction-level
parallelism. The point of the review is the question it leaves open. A general-purpose core spends
most of its energy on fetching, decoding and moving data, and very little on the arithmetic itself.
AI workloads are dominated by a small number of dense linear algebra operations, and that makes them
a good target for hardware that drops generality in exchange for efficiency.

The lecture then presents the course project. We introduce the DE10-Lite and its resources as an
architect would count them: logic elements, embedded 18x18 multipliers, M9K on-chip memory blocks,
and the 64 MB SDRAM on a 16-bit interface. These numbers are the budget for the whole semester.

Goal: understand why dedicated accelerators exist and what the course will build.

Topics: frequency and power walls, multicore to manycore, energy cost of computation versus data
movement, specialization, the DE10-Lite resource budget.

Hands-on: Quartus project setup, a first design on the board, a working data link between the host
and the FPGA, and a written inventory of the device resources.

Deliverable: L1, a board that receives data from the host and returns a result, with the resource
inventory.

### Lecture 2: AI workloads as an architect sees them

Before designing hardware we need to describe precisely what it has to compute. This lecture
reduces neural network layers to their arithmetic. A fully connected layer is a matrix
multiplication. A convolution is a structured set of dot products that can be rewritten as a matrix
multiplication. Attention in a transformer is a sequence of matrix products with a softmax between
them. For each layer we count multiply-accumulate operations, the bytes of weights and activations
it reads and writes, and the memory it needs to hold.

We introduce the two test-case models of the course: a small CNN for image classification on MNIST
and a small language model from the TinyStories family, with a parameter count on the order of
hundreds of thousands. Both are written as plain Python reference models, which become the golden
reference for every hardware result later in the semester.

Goal: describe a model as a list of operations with their compute and memory cost.

Topics: GEMM, convolution, attention, multiply-accumulate counts, weight and activation footprints,
the difference between training and inference, prefill and decode in language models.

Hands-on: run both reference models in Python, write a per-layer table of operations, bytes moved and
memory footprint.

Deliverable: L2, the per-layer cost table for both models.

### Lecture 3: The roofline model and the memory wall

This lecture gives the course its main analytical tool. Arithmetic intensity, the number of
operations per byte moved from memory, decides whether a computation is limited by compute or by
bandwidth. The roofline model draws this as two limits, the peak compute rate and the peak memory
bandwidth, meeting at a ridge point. A layer whose intensity falls below the ridge point cannot use
all the compute units, however many there are.

We separate three properties of memory that are often confused: bandwidth, the width of the
interface, and capacity. We then place the layers from lecture 2 on the roofline. Convolution layers
reuse each weight many times and tend to sit at high intensity. Token-by-token generation in a
transformer reads every weight once per token and sits far below the ridge point. This is the memory
wall in its plainest form, and it is the reason a language model and a CNN need different design
choices.

Goal: predict the bound of each layer on a given device.

Topics: arithmetic intensity, roofline, ridge point, memory bandwidth, interface width, capacity,
data reuse, the memory wall.

Hands-on: measure the real read and write bandwidth of the board's SDRAM, compute the peak compute
rate from the multiplier count and clock, draw the DE10-Lite roofline, and place every layer of both
models on it.

Deliverable: L3, the measured roofline with both models placed on it.

### Lecture 4: Number formats and quantization

Floating point is expensive in logic and in memory. This lecture covers the number formats used in
AI hardware, from FP32 through FP16 and BF16 to INT8 and INT4, and the fixed-point arithmetic that a
small FPGA implements well. We discuss scale factors, zero points, per-tensor and per-channel
quantization, rounding, saturation, and the width needed in the accumulator so that a long dot
product does not overflow.

Quantization changes three things at once: the accuracy of the model, the cost of each arithmetic
unit, and the number of bytes that have to move. The third effect shifts every layer on the roofline,
which ties this lecture back to the previous one.

Goal: choose a number format and quantify its effect on accuracy, area and bandwidth.

Topics: floating-point and integer formats, fixed-point arithmetic, post-training quantization,
scale and zero point, accumulator width, the effect of quantization on arithmetic intensity.

Hands-on: quantize the CNN to INT8 in Python, measure the accuracy loss, and write an integer-only
reference model whose results the hardware will have to match bit for bit.

Deliverable: L4, the quantized CNN with its accuracy report and bit-exact reference.

### Lecture 5: The MAC array and systolic dataflow

The multiply-accumulate unit is the basic building block of every AI accelerator. This lecture moves
from a single MAC to arrays of them. We study the systolic array, in which data moves rhythmically
between neighboring processing elements so that each value fetched from memory is used many times.
We compare the main dataflows, weight stationary, output stationary and input stationary, by what
each keeps in place and what each moves.

Goal: design a compute array and choose its dataflow.

Topics: MAC units, pipelining, systolic arrays, dataflow taxonomy, mapping the array onto the
embedded multipliers of the FPGA, timing closure.

Hands-on: write a parameterized systolic array in Verilog, verify it in simulation against the
Python reference, and synthesize it to find the largest array that fits the device and its clock.

Deliverable: L5, a verified systolic array with its area and timing report.

### Lecture 6: Memory hierarchy for accelerators

A compute array is only as fast as the data delivered to it. This lecture covers the memory system
of an accelerator: on-chip buffers, scratchpads compared with caches, tiling a large matrix so that
each tile fits on chip, and double buffering so that loading the next tile overlaps computing the
current one. We discuss how tile sizes are chosen to maximize reuse within the on-chip capacity, and
how the external memory controller and DMA engine move data.

Goal: keep the compute array busy by managing data movement explicitly.

Topics: scratchpad memory, tiling, loop ordering, data reuse, double buffering, DMA, the SDRAM
controller, burst access.

Hands-on: connect the systolic array to SDRAM through double-buffered M9K tiles and run a large
matrix multiplication that does not fit on chip. Measure the achieved throughput against the
roofline prediction.

Deliverable: L6, a working tiled GEMM engine with measured throughput.

### Lecture 7: Mapping convolution

With a working matrix engine, the question becomes how to run a convolution on it. We compare
lowering the convolution to a matrix multiplication (im2col) with computing it directly using line
buffers, and discuss the memory cost of each. We also cover the operations that surround the
convolution: bias, activation functions, pooling and requantization between layers.

Goal: map a full CNN layer onto the accelerator.

Topics: im2col, direct convolution, line buffers, layer fusion, activation and pooling units,
requantization.

Hands-on: run the convolution layers of the quantized CNN on the engine and compare the output of
each layer with the reference model.

Deliverable: L7, verified convolution layers.

### Lecture 8: CNN on the board

This session brings the first part of the course together. The full quantized CNN runs on the
DE10-Lite, classifying images sent from the host. Teams measure accuracy, latency and throughput,
and compare the measured performance of every layer with its place on the roofline from lecture 3.
The discussion focuses on where the measured numbers depart from the model and why.

Goal: an end-to-end CNN accelerator, measured and explained.

Topics: end-to-end integration, latency and throughput, utilization of the compute array, comparing
measurement with model.

Hands-on: full CNN inference on the board with a live demonstration.

Deliverable: Milestone 1, the running CNN with a short report of measured results against the
roofline.

### Lecture 9: The host and the accelerator

An accelerator does not run alone. This lecture covers how a host controls it: the command or
instruction stream, control registers, synchronization, and the software layer that turns a model
into a sequence of accelerator operations. We place a soft-core processor (Nios V) on the FPGA as
the controller and compare this with control from an external host. We also look briefly at how the
software side of real accelerators works: model graphs, operator lowering and scheduling.

Goal: make the accelerator programmable rather than hard-wired to one model.

Topics: host and device interface, command queues, control and status registers, soft-core
controllers, drivers, operator lowering, scheduling layers onto hardware.

Hands-on: add a Nios V controller that reads a layer description and drives the engine, so that the
same hardware runs different models.

Deliverable: L8, the CNN running under program control.

### Lecture 10: The transformer in hardware

A transformer needs more than matrix multiplication. This lecture covers the parts that a CNN does
not have. In token-by-token generation the main operation becomes a matrix-vector product, which
has almost no weight reuse and is bound by memory bandwidth. Attention needs a softmax, and every
block needs a normalization layer; both are non-linear functions that have to be approximated in
hardware with lookup tables or piecewise methods. The KV cache grows with every generated token and
competes for memory capacity.

Goal: add the units a transformer needs and understand why its bottleneck differs from a CNN's.

Topics: matrix-vector products, softmax and normalization in fixed point, lookup tables and
piecewise approximation, the KV cache, prefill compared with decode.

Hands-on: implement a matrix-vector unit and the non-linear units, verify them against the reference
model, and measure the bandwidth bound of decode.

Deliverable: L9, verified transformer building blocks.

### Lecture 11: TinyStories end to end

The small TinyStories model runs on the board and generates text. Its weights do not fit in the
on-chip memory of the device, so they stream from SDRAM for every token, and the measured tokens per
second is set almost entirely by memory bandwidth. Teams compare this with the CNN, where the same
hardware was limited by compute, and use the roofline to explain the difference.

Goal: an end-to-end language model on the accelerator, measured and explained.

Topics: weight streaming, tokens per second, the effect of quantization on decode speed, batching
and why it helps, comparing two workloads on one accelerator.

Hands-on: generate text on the board from a prompt sent by the host, measure tokens per second and
SDRAM utilization.

Deliverable: Milestone 2, the running language model with a short report comparing it to the CNN.

### Lecture 12: GPUs, commercial accelerators and scale-out

The final lecture widens the view from the board to the industry. We study how a GPU is organized,
streaming multiprocessors, warps and the SIMT model, shared memory and tensor cores, and how it runs
the same GEMM the students built. We look at the design choices of dedicated accelerators such as
TPUs and other neural processing units, and at high-bandwidth memory as the industry's answer to the
memory wall. We then cover how work is spread across many elements and many chips: data, tensor and
pipeline parallelism, the interconnect between devices, and the communication cost they introduce.

Goal: relate the course accelerator to the architectures used in practice.

Topics: GPU architecture, SIMT, tensor cores, systolic accelerators in industry, high-bandwidth
memory, sparsity, data, tensor and pipeline parallelism, interconnect.

Hands-on: the competition specification is published at the end of this session. It fixes a
TinyStories transformer exactly: number of layers, model width, number of heads, context length,
vocabulary, number format, the quantized weights, and the set of test prompts. It also fixes the
rules: the DE10-Lite board as supplied, its clock sources, the host interface, and the requirement
that every generated token match the reference output exactly. The lecturer's reference
implementation and its measured tokens per second are published with it. Each team analyzes the
specified model on its own roofline and writes a plan stating which bottleneck it will attack and
what gain it expects.

Deliverable: the competition plan, with a performance model of the team's intended design.

### Lecture 13: The final competition

Each team runs its implementation of the specified transformer on the board in front of the class.
The staff measure performance on the published test prompts under identical conditions, and every
output is checked token by token against the reference; an entry that produces a different output
is not ranked. The primary measure is generation speed in tokens per second. Teams that beat the
lecturer's reference implementation are recognized, and all entries are ranked.

Each team then presents its design: the bottleneck it chose, the architectural changes it made, the
gain it predicted and the gain it measured, and where the two differ, why. Teams should expect
questions about their own design from the room and from the staff.

Format: measured competition runs on the board, followed by team presentations.

Deliverable: the competition entry, its repository and the presentation.

---

## 8. Tools and environment

Each team works with a Terasic DE10-Lite board, based on the Intel MAX 10 10M50 device, for the
whole semester. Design is done in Intel Quartus Prime Lite Edition, and simulation in ModelSim or
Questa Intel FPGA Edition. The controller of lecture 9 is a Nios V soft-core processor. Reference
models, quantization and analysis are done in Python with PyTorch and NumPy. Every hardware result
in the course is checked against a Python reference model before it is measured on the board.

---

## 9. Assignments and projects

| Number | Title | Type | Weight | Due |
|---|---|---|---|---|
| L1 to L9 | Weekly labs | Team lab | 25% | Weekly |
| M1 | CNN on the board | Milestone | 20% | Week 8 |
| M2 | TinyStories on the board | Milestone | 20% | Week 11 |
| C | Final competition: plan, implementation and presentation | Team competition | 35% | Week 13 |

---

## 10. Grading

| Component | Weight |
|---|---|
| Weekly labs | 25% |
| Milestone 1, CNN on the board | 20% |
| Milestone 2, TinyStories on the board | 20% |
| Final competition: correctness, measured performance and presentation | 35% |
| Total | 100% |

---

## 11. Resources

### Videos

TBD

### Reading

TBD

### Links and references

TBD

---

## 12. Policies

TBD. Attendance, AI usage policy, collaboration, late submissions, academic integrity.

---

## 13. Frequently asked questions

TBD
