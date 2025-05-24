# define object
ticket = Object.new

# create properties for new ticket
def ticket.date
  "1903-01-02"
end
def ticket.venue
  "Town Hall"
end
def ticket.event
  "Author's reading"
end
def ticket.performer
  "Mark Twain"
end
def ticket.seat
  "Second Balcony, row J, seat 12"
end
def ticket.price
  5.50
end
# query the object
# String interpolation
puts "This ticket is for: #{ticket.event} at #{ticket.venue} on #{ticket.date}. The performer is #{ticket.performer}. The seat is #{ticket.seat}, and the cost is $#{"%.2f." % ticket.price}"
