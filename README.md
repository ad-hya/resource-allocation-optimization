**Resource Allocation Optimization (Linear Programming)**

**Overview**  
This project implements a linear programming (LP) optimization model to allocate limited resources across competing routes under capacity constraints. The objective is to maximize total operational benefit using structured decision variables, an objective function, and linear constraints.

The project demonstrates foundational operations research and decision science concepts applicable to real-world operational systems such as airline resource planning.

**Problem Formulation**

Decision Variables

- Amount of resources allocated to each route.

Objective Function

- Maximize total operational benefit across all routes.

Constraints

- Total allocated resources cannot exceed available capacity.  
- All allocations must be non-negative.

Technologies Used

- Python  
- PuLP (Linear Programming)

 **How to Run**  
1\. Install dependencies:  
   \`\`\`bash  
 	     pip install \-r requirements.txt

2\. Run the optimization model:  
python optimization\_model.py

