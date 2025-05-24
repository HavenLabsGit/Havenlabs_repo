obj = Object.new
def obj.arg(a,b,*c)
  puts "I can take one or more arguments!"
  p a, b, c
end

obj.arg(1,2,3,4, 5)
