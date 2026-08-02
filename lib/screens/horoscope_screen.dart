import 'package:flutter/material.dart';

class HoroscopeScreen extends StatelessWidget {
  const HoroscopeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Horoscope"), centerTitle: true),

      body: ListView(
        padding: const EdgeInsets.all(16),

        children: [
          Card(
            elevation: 4,
            child: Padding(
              padding: const EdgeInsets.all(16),

              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,

                children: const [
                  Text(
                    "Birth Details",
                    style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold),
                  ),

                  SizedBox(height: 15),

                  Text("Name :"),
                  Text("Gender :"),
                  Text("DOB :"),
                  Text("TOB :"),
                  Text("Birth Place :"),
                ],
              ),
            ),
          ),

          SizedBox(height: 20),

          Card(
            elevation: 4,
            child: Padding(
              padding: EdgeInsets.all(16),

              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,

                children: [
                  Text(
                    "Quick Details",
                    style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold),
                  ),

                  SizedBox(height: 15),

                  ListTile(
                    leading: Icon(Icons.star),
                    title: Text("Lagna"),
                    trailing: Text("--"),
                  ),

                  ListTile(
                    leading: Icon(Icons.nightlight),
                    title: Text("Rasi"),
                    trailing: Text("--"),
                  ),

                  ListTile(
                    leading: Icon(Icons.auto_awesome),
                    title: Text("Nakshatra"),
                    trailing: Text("--"),
                  ),

                  ListTile(
                    leading: Icon(Icons.circle),
                    title: Text("Pada"),
                    trailing: Text("--"),
                  ),
                ],
              ),
            ),
          ),

          SizedBox(height: 20),

          SizedBox(
            height: 55,

            child: ElevatedButton.icon(
              onPressed: () {},

              icon: Icon(Icons.auto_awesome),

              label: Text(
                "AI Horoscope Analysis",
                style: TextStyle(fontSize: 18),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
