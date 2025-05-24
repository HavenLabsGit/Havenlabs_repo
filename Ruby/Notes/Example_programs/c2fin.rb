#!/usr/bin/env ruby

puts "Reading Celsius temperature value from data file..."
num = File.read("temp.dat")
celsius = num.to_i
farhrenheit = (celsius.to_i * 9 / 5) + 32
puts "The number is " + num
print "The farhenheit equivalent is "
print "Result: "
puts farhrenheit
