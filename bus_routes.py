class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:      
        graph = {}
        route_number = 0


      
        for route in routes:
            for stop in route:
                if(graph.get(stop)):
                    graph[stop] = graph[stop] + [route_number]
                else:
                    graph[stop] = [route_number]
            
            route_number += 1
        
        buses = 1
        queue = deque()

        if(graph.get(source)):
            routes_stop = graph[source]
        else:
            return -1

        if(source == target):
            return 0
        
        visited_routes = set()
        visited_stops = set([source])

        for route in routes_stop:
            queue.append([route, buses])
            #visited_routes.add(route)

        while(queue):

            
            queue_current = queue.popleft()
            current_route = queue_current[0]                      
            stops = routes[current_route]
            
            for stop in stops:
                #print(visited_stops)
                if(stop not in visited_stops):
                    visited_stops.add(stop)

                    if(stop==target):
                        return(queue_current[1])
                    else:
                        routes_stop = graph[stop]

                        for route in routes_stop:

                            if(route not in visited_routes):
                                new_buses = queue_current[1] + 1
                                queue.append([route, new_buses])
                                visited_routes.add(route)
                
        return -1
            
            
            
                    
            