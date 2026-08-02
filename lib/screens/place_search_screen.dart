import 'package:flutter/material.dart';
import 'package:dio/dio.dart';

class PlaceSearchScreen extends StatefulWidget {
  const PlaceSearchScreen({super.key});

  @override
  State<PlaceSearchScreen> createState() => _PlaceSearchScreenState();
}

class _PlaceSearchScreenState extends State<PlaceSearchScreen> {
  final TextEditingController searchController = TextEditingController();

  List places = [];
  bool loading = false;

  Future<void> search(String value) async {
    if (value.trim().length < 2) {
      setState(() {
        places = [];
      });
      return;
    }

    setState(() {
      loading = true;
    });

    try {
      final response = await Dio().get(
        "https://nominatim.openstreetmap.org/search",
        queryParameters: {
          "q": value,
          "format": "jsonv2",
          "addressdetails": 1,
          "countrycodes": "in",
          "limit": 20,
        },
        options: Options(
          headers: {"User-Agent": "AstrologyAI", "Accept": "application/json"},
        ),
      );
      debugPrint("Status: ${response.statusCode}");
      debugPrint("Data count: ${response.data.length}");
      debugPrint(response.data.toString());
      if (response.statusCode == 200) {
        setState(() {
          places = List<Map<String, dynamic>>.from(response.data);
        });
      }
    } catch (e) {
      debugPrint(e.toString());
    }

    setState(() {
      loading = false;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Search Place")),
      body: Column(
        children: [
          Padding(
            padding: const EdgeInsets.all(12),
            child: TextField(
              controller: searchController,
              onChanged: (value) async {
                if (value.length < 2) {
                  setState(() {
                    places = [];
                  });
                  return;
                }

                await search(value);
              },
              decoration: const InputDecoration(
                hintText: "Search City / Village",
                prefixIcon: Icon(Icons.search),
                border: OutlineInputBorder(),
              ),
            ),
          ),

          if (loading)
            const Padding(
              padding: EdgeInsets.all(20),
              child: CircularProgressIndicator(),
            ),

          Expanded(
            child: ListView.builder(
              itemCount: places.length,
              itemBuilder: (context, index) {
                final item = places[index];

                return Card(
                  margin: const EdgeInsets.symmetric(
                    horizontal: 10,
                    vertical: 3,
                  ),
                  child: ListTile(
                    leading: const Icon(Icons.location_on, color: Colors.red),

                    title: Text(
                      item["display_name"],
                      maxLines: 2,
                      overflow: TextOverflow.ellipsis,
                    ),

                    onTap: () {
                      Navigator.pop(context, item);
                    },
                  ),
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}
