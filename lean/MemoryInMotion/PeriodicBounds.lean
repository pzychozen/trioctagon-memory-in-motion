module

public import Mathlib
public section

namespace MemoryInMotion.PeriodicBounds

theorem multiplier_tail_bounds :
    (7:ℚ)/30*(106/1000)+(538/1000)/3*(10/49)*(264576/100000) < 13/100 ∧
    (7:ℚ)/30*(106/1000)+(538/1000)/5*(118/343)*(264576/100000) < 13/100 ∧
    (7:ℚ)/30*(106/1000)+(538/1000)/7*(254/2401)*(264576/100000) < 13/100 ∧
    2*(538:ℚ)/1000/9 < 13/100 := by norm_num
theorem first_multiplier_lower :
    (2:ℚ)/5 < (535/1000)*(755/1000)*(1-4/1536) := by norm_num
theorem denominator_bound : 1-(1+(156:ℚ)/100)*(13/100) > 66/100 := by norm_num
theorem parameter_bound : (3:ℚ)/2/(1-375/10000) < 156/100 := by norm_num
theorem map_bound : (31:ℚ)/100*(375/10000) < 5/100 := by norm_num
theorem contraction_bound :
    (31:ℚ)/100*(104/1000) + (34/100)*((3/2)*(104/1000)/(1-375/10000)^2)*(375/10000)
       < 4/100 := by norm_num
theorem stock_second_harmonic_margin : (2+(5:ℚ)/100)*(5/100) < 1/2 := by norm_num

-- Antiderivative values for integral x F(x) dx on the two cubic pieces.
theorem tent_first_moment :
    ((1:ℚ)/3-1/4+1/10) + ((2^2*4/6-2^3*4/6+2^4/4-2^5/30) -
      (4/6-4/6+1/4-1/30)) = 7/30 := by norm_num
end MemoryInMotion.PeriodicBounds
